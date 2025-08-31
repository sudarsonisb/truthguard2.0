# Deployment Guide

## Overview

This guide covers deploying the Spot-Fake application to various environments, from local development to production cloud deployments.

## Deployment Options

### 1. Docker Deployment (Recommended)

#### Prerequisites
- Docker 20.10+
- Docker Compose 2.0+

#### Build and Run
```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

#### Docker Configuration

**Dockerfile.backend**
```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/src ./src
COPY config ./config

ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["uvicorn", "spot_fake_backend.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Dockerfile.frontend**
```dockerfile
FROM node:18-alpine as build

WORKDIR /app

COPY frontend/package*.json ./
RUN npm ci --only=production

COPY frontend/src ./src
COPY frontend/public ./public
COPY frontend/index.html .
COPY frontend/vite.config.js .
COPY frontend/tailwind.config.js .
COPY frontend/postcss.config.js .

RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80
```

**docker-compose.yml**
```yaml
version: '3.8'

services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    ports:
      - "8000:8000"
    environment:
      - DEBUG=False
      - LOG_LEVEL=INFO
    env_file:
      - config/.env
    volumes:
      - ./config:/app/config:ro
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    ports:
      - "80:80"
    depends_on:
      - backend
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost"]
      interval: 30s
      timeout: 10s
      retries: 3

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data

volumes:
  redis_data:
```

### 2. Cloud Deployment

#### AWS ECS (Elastic Container Service)

**task-definition.json**
```json
{
  "family": "spot-fake",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "executionRoleArn": "arn:aws:iam::ACCOUNT:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "your-registry/spot-fake-backend:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DEBUG",
          "value": "False"
        }
      ],
      "secrets": [
        {
          "name": "SAFE_BROWSING_API_KEY",
          "valueFrom": "arn:aws:secretsmanager:region:account:secret:spot-fake/api-keys"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/spot-fake",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "backend"
        }
      }
    },
    {
      "name": "frontend",
      "image": "your-registry/spot-fake-frontend:latest",
      "portMappings": [
        {
          "containerPort": 80,
          "protocol": "tcp"
        }
      ]
    }
  ]
}
```

#### Google Cloud Run

**cloudbuild.yaml**
```yaml
steps:
  # Build backend
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'gcr.io/$PROJECT_ID/spot-fake-backend', '-f', 'Dockerfile.backend', '.']
  
  # Build frontend
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'gcr.io/$PROJECT_ID/spot-fake-frontend', '-f', 'Dockerfile.frontend', '.']
  
  # Push images
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'gcr.io/$PROJECT_ID/spot-fake-backend']
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'gcr.io/$PROJECT_ID/spot-fake-frontend']
  
  # Deploy to Cloud Run
  - name: 'gcr.io/cloud-builders/gcloud'
    args: [
      'run', 'deploy', 'spot-fake-backend',
      '--image', 'gcr.io/$PROJECT_ID/spot-fake-backend',
      '--platform', 'managed',
      '--region', 'us-central1',
      '--allow-unauthenticated'
    ]
```

#### Azure Container Instances

**azure-deploy.yaml**
```yaml
apiVersion: 2021-03-01
location: eastus
name: spot-fake
properties:
  containers:
  - name: backend
    properties:
      image: yourregistry/spot-fake-backend:latest
      resources:
        requests:
          cpu: 0.5
          memoryInGb: 1
      ports:
      - port: 8000
      environmentVariables:
      - name: DEBUG
        value: 'False'
  - name: frontend
    properties:
      image: yourregistry/spot-fake-frontend:latest
      resources:
        requests:
          cpu: 0.5
          memoryInGb: 1
      ports:
      - port: 80
  ipAddress:
    type: Public
    ports:
    - protocol: tcp
      port: 80
    - protocol: tcp
      port: 8000
  osType: Linux
type: Microsoft.ContainerInstance/containerGroups
```

### 3. Kubernetes Deployment

#### Namespace and ConfigMap
```yaml
# namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: spot-fake

---
# configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: spot-fake-config
  namespace: spot-fake
data:
  DEBUG: "False"
  LOG_LEVEL: "INFO"
  SAFE_BROWSING_BASE_URL: "https://safebrowsing.googleapis.com"
```

#### Secrets
```yaml
# secrets.yaml
apiVersion: v1
kind: Secret
metadata:
  name: spot-fake-secrets
  namespace: spot-fake
type: Opaque
stringData:
  SAFE_BROWSING_API_KEY: "your-api-key"
  GEMINI_API_KEY: "your-gemini-key"
```

#### Backend Deployment
```yaml
# backend-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: spot-fake-backend
  namespace: spot-fake
spec:
  replicas: 3
  selector:
    matchLabels:
      app: spot-fake-backend
  template:
    metadata:
      labels:
        app: spot-fake-backend
    spec:
      containers:
      - name: backend
        image: yourregistry/spot-fake-backend:latest
        ports:
        - containerPort: 8000
        envFrom:
        - configMapRef:
            name: spot-fake-config
        - secretRef:
            name: spot-fake-secrets
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
        resources:
          requests:
            cpu: 200m
            memory: 512Mi
          limits:
            cpu: 500m
            memory: 1Gi

---
apiVersion: v1
kind: Service
metadata:
  name: spot-fake-backend-service
  namespace: spot-fake
spec:
  selector:
    app: spot-fake-backend
  ports:
  - port: 8000
    targetPort: 8000
  type: ClusterIP
```

#### Frontend Deployment
```yaml
# frontend-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: spot-fake-frontend
  namespace: spot-fake
spec:
  replicas: 2
  selector:
    matchLabels:
      app: spot-fake-frontend
  template:
    metadata:
      labels:
        app: spot-fake-frontend
    spec:
      containers:
      - name: frontend
        image: yourregistry/spot-fake-frontend:latest
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 100m
            memory: 256Mi
          limits:
            cpu: 200m
            memory: 512Mi

---
apiVersion: v1
kind: Service
metadata:
  name: spot-fake-frontend-service
  namespace: spot-fake
spec:
  selector:
    app: spot-fake-frontend
  ports:
  - port: 80
    targetPort: 80
  type: LoadBalancer
```

#### Ingress Configuration
```yaml
# ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: spot-fake-ingress
  namespace: spot-fake
  annotations:
    kubernetes.io/ingress.class: nginx
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  tls:
  - hosts:
    - api.spot-fake.com
    - spot-fake.com
    secretName: spot-fake-tls
  rules:
  - host: spot-fake.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: spot-fake-frontend-service
            port:
              number: 80
  - host: api.spot-fake.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: spot-fake-backend-service
            port:
              number: 8000
```

## Environment Configuration

### Production Environment Variables
```bash
# Application
DEBUG=False
LOG_LEVEL=WARNING
ENVIRONMENT=production

# API Keys
SAFE_BROWSING_API_KEY=your_production_key
GEMINI_API_KEY=your_production_key

# Security
CORS_ORIGINS=https://your-domain.com,https://api.your-domain.com
ALLOWED_HOSTS=your-domain.com,api.your-domain.com

# Performance
CACHE_TTL=300
MAX_WORKERS=4
RATE_LIMIT_PER_MINUTE=100

# Monitoring
SENTRY_DSN=your_sentry_dsn
DATADOG_API_KEY=your_datadog_key
```

### Security Configuration

#### SSL/TLS Setup
```nginx
# nginx.conf for HTTPS
server {
    listen 443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /etc/ssl/certs/your-domain.crt;
    ssl_certificate_key /etc/ssl/private/your-domain.key;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512:ECDHE-RSA-AES256-GCM-SHA384;
    ssl_prefer_server_ciphers off;
    
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;

    location / {
        proxy_pass http://frontend:80;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api/ {
        proxy_pass http://backend:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

#### Security Headers (FastAPI)
```python
# In backend middleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware

# Add security middleware
app.add_middleware(HTTPSRedirectMiddleware)
app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["your-domain.com", "*.your-domain.com"]
)

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

## Monitoring and Logging

### Health Check Endpoints
```python
# Enhanced health check for production
@app.get("/health/detailed")
async def detailed_health_check():
    """Comprehensive health check for monitoring systems."""
    checks = {
        "database": await check_database_connection(),
        "safe_browsing_api": await check_safe_browsing_api(),
        "gemini_api": await check_gemini_api(),
        "cache": await check_cache_connection(),
        "disk_space": check_disk_space(),
        "memory_usage": check_memory_usage()
    }
    
    all_healthy = all(checks.values())
    status_code = 200 if all_healthy else 503
    
    return JSONResponse(
        status_code=status_code,
        content={
            "status": "healthy" if all_healthy else "unhealthy",
            "checks": checks,
            "timestamp": datetime.utcnow().isoformat()
        }
    )
```

### Logging Configuration
```python
# logging_config.py
import logging
import sys

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('/var/log/spot-fake/app.log')
        ]
    )

# Structured logging for production
import structlog

structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)
```

### Monitoring Setup (Prometheus + Grafana)
```yaml
# monitoring/prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'spot-fake-backend'
    static_configs:
      - targets: ['backend:8000']
    metrics_path: '/metrics'
    scrape_interval: 5s

  - job_name: 'spot-fake-frontend'
    static_configs:
      - targets: ['frontend:80']
    metrics_path: '/metrics'
    scrape_interval: 5s
```

## CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Setup Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.13'
    
    - name: Install dependencies
      run: |
        pip install -r backend/requirements.txt
        pip install pytest
    
    - name: Run tests
      run: pytest backend/tests/
    
    - name: Setup Node.js
      uses: actions/setup-node@v3
      with:
        node-version: '18'
    
    - name: Install frontend dependencies
      run: cd frontend && npm ci
    
    - name: Run frontend tests
      run: cd frontend && npm test

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Build and push Docker images
      env:
        REGISTRY: ghcr.io
        IMAGE_NAME: ${{ github.repository }}
      run: |
        echo ${{ secrets.GITHUB_TOKEN }} | docker login $REGISTRY -u ${{ github.actor }} --password-stdin
        docker build -t $REGISTRY/$IMAGE_NAME/backend:latest -f Dockerfile.backend .
        docker build -t $REGISTRY/$IMAGE_NAME/frontend:latest -f Dockerfile.frontend .
        docker push $REGISTRY/$IMAGE_NAME/backend:latest
        docker push $REGISTRY/$IMAGE_NAME/frontend:latest

  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
    - name: Deploy to production
      run: |
        # Add your deployment commands here
        echo "Deploying to production..."
```

## Performance Optimization

### Caching Strategy
```python
# Redis cache for production
import redis
from functools import wraps

redis_client = redis.Redis(host='redis', port=6379, db=0)

def cache_result(ttl=300):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            cache_key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            
            # Try to get from cache
            cached = redis_client.get(cache_key)
            if cached:
                return json.loads(cached)
            
            # Execute function and cache result
            result = await func(*args, **kwargs)
            redis_client.setex(cache_key, ttl, json.dumps(result))
            return result
        return wrapper
    return decorator
```

### Database Optimization
```python
# Connection pooling for database
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=20,
    max_overflow=30,
    pool_pre_ping=True,
    pool_recycle=3600
)
```

## Backup and Recovery

### Database Backup
```bash
#!/bin/bash
# backup-db.sh
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups/database"

# Create backup
pg_dump $DATABASE_URL > $BACKUP_DIR/backup_$DATE.sql

# Compress backup
gzip $BACKUP_DIR/backup_$DATE.sql

# Upload to S3
aws s3 cp $BACKUP_DIR/backup_$DATE.sql.gz s3://your-backup-bucket/database/

# Clean old backups (keep last 30 days)
find $BACKUP_DIR -name "backup_*.sql.gz" -mtime +30 -delete
```

### Configuration Backup
```bash
#!/bin/bash
# backup-config.sh
tar -czf /backups/config/config_$(date +%Y%m%d).tar.gz config/
aws s3 sync /backups/config/ s3://your-backup-bucket/config/
```

## Troubleshooting

### Common Deployment Issues

1. **Container Won't Start**
   ```bash
   # Check logs
   docker logs container-name
   
   # Debug container
   docker run -it --entrypoint /bin/bash image-name
   ```

2. **High Memory Usage**
   ```bash
   # Check memory usage
   docker stats
   
   # Optimize Python memory
   export PYTHONMALLOC=malloc
   export MALLOC_TRIM_THRESHOLD_=100000
   ```

3. **SSL Certificate Issues**
   ```bash
   # Check certificate
   openssl x509 -in certificate.crt -text -noout
   
   # Test SSL connection
   openssl s_client -connect your-domain.com:443
   ```

### Monitoring Alerts
```yaml
# alerting-rules.yml
groups:
- name: spot-fake.rules
  rules:
  - alert: HighErrorRate
    expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.1
    for: 5m
    annotations:
      summary: High error rate detected
      
  - alert: HighMemoryUsage
    expr: memory_usage_percent > 90
    for: 2m
    annotations:
      summary: High memory usage
```

## Security Checklist

- [ ] HTTPS enabled with valid certificates
- [ ] Security headers configured
- [ ] API keys stored in secrets management
- [ ] CORS properly configured
- [ ] Rate limiting implemented
- [ ] Input validation on all endpoints
- [ ] Logging configured (no sensitive data)
- [ ] Database access restricted
- [ ] Container images scanned for vulnerabilities
- [ ] Network policies configured
- [ ] Backup and recovery tested

## Support and Maintenance

### Regular Maintenance Tasks
1. **Weekly**: Review logs and metrics
2. **Monthly**: Update dependencies and security patches
3. **Quarterly**: Performance review and optimization
4. **Annually**: Security audit and penetration testing

### Support Contacts
- **Infrastructure**: ops@your-company.com
- **Application**: dev@your-company.com
- **Security**: security@your-company.com