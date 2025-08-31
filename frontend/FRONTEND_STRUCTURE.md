# Frontend Structure Documentation
**Author: Sudarson Roy Pratihar**

This document provides detailed documentation for the React-based frontend of the spot-fake project.

## 🎨 Frontend Architecture Overview

The frontend is built using **React 18** with **Vite** as the build tool, following modern React development practices with component-based architecture and Tailwind CSS for styling.

## 📁 Directory Structure

```
frontend/
├── src/                            # Source code
│   ├── components/                 # React components
│   │   ├── ui/                     # Basic UI components
│   │   │   ├── button.jsx          # Button component
│   │   │   ├── card.jsx            # Card component
│   │   │   ├── checkbox.jsx        # Checkbox component
│   │   │   ├── input.jsx           # Input component
│   │   │   └── radio-group.jsx     # Radio group component
│   │   ├── Footer.jsx              # App footer
│   │   ├── Header.jsx              # App header
│   │   ├── ProgressPanel.jsx       # Progress tracking display
│   │   ├── RecentScans.jsx         # Recent scans history
│   │   ├── ResultsCard.jsx         # Individual result card
│   │   ├── ResultsPanel.jsx        # Results display panel
│   │   ├── ScanComparison.jsx      # Scan comparison interface
│   │   ├── ScanResult.jsx          # Single scan result display
│   │   ├── ScannerForm.jsx         # URL input form
│   │   └── WizardScanner.jsx       # Main scanning wizard
│   ├── pages/                      # Page components
│   │   └── SpotTheFakeApp.jsx      # Main application page
│   ├── api/                        # API integration
│   │   └── scanApi.js              # Backend API calls
│   ├── App.jsx                     # Root application component
│   ├── App.module.css              # Component-specific styles
│   ├── main.jsx                    # React entry point
│   └── index.css                   # Global styles and Tailwind imports
├── public/                         # Static assets (auto-generated)
├── index.html                      # HTML template
├── package.json                    # Dependencies and scripts
├── package-lock.json               # Dependency lock file
├── vite.config.js                  # Vite configuration
├── tailwind.config.js              # Tailwind CSS configuration
├── postcss.config.js               # PostCSS configuration
└── FRONTEND_STRUCTURE.md           # This documentation file
```

## 🧩 Component Architecture

### UI Components (`components/ui/`)

#### Basic Components
- **`button.jsx`**: Reusable button component with variants
- **`card.jsx`**: Card container component for content sections
- **`checkbox.jsx`**: Checkbox input component
- **`input.jsx`**: Text input component with validation
- **`radio-group.jsx`**: Radio button group component

These follow a **design system approach** for consistency across the application.

### Feature Components (`components/`)

#### Layout Components
- **`Header.jsx`**: Application header with navigation
- **`Footer.jsx`**: Application footer with links and info

#### Scanning Interface
- **`WizardScanner.jsx`**: Main scanning wizard (6.3KB)
  - Multi-step scanning process
  - URL input and validation
  - Progress tracking integration
  - Results display coordination

- **`ScannerForm.jsx`**: URL input form component
  - Form validation
  - URL format checking
  - Submit handling

#### Results Display
- **`ResultsPanel.jsx`**: Comprehensive results display (2.1KB)
  - Analysis results rendering
  - Security indicators
  - Detailed breakdown display

- **`ResultsCard.jsx`**: Individual result card component
  - Summary display
  - Quick actions
  - Status indicators

- **`ScanResult.jsx`**: Single scan result component (1.3KB)
  - Detailed result information
  - Risk assessment display
  - Recommendation display

#### History and Comparison
- **`RecentScans.jsx`**: Recent scans history (1.4KB)
  - Scan history management
  - Quick re-scan functionality
  - Historical data display

- **`ScanComparison.jsx`**: Scan comparison interface (1.5KB)
  - Side-by-side comparison
  - Difference highlighting
  - Comparative analysis

#### Progress Tracking
- **`ProgressPanel.jsx`**: Real-time progress display
  - WebSocket integration
  - Progress indicators
  - Status updates

### Page Components (`pages/`)

#### Main Application
- **`SpotTheFakeApp.jsx`**: Main application page (9.8KB)
  - Primary application container
  - State management
  - Component orchestration
  - Routing logic

## 🔗 API Integration (`api/`)

### Backend Communication
- **`scanApi.js`**: Backend API integration
  - HTTP requests to FastAPI backend
  - Error handling
  - Response parsing
  - WebSocket connections

### API Endpoints Integration
```javascript
// Smart Shield - Ultra-fast analysis (<1s)
POST /smart-shield
- Quick safety check with caching
- Rule-based threat detection
- Google Safe Browsing integration

// Insight Shield - Comprehensive analysis (10-30s)
POST /comprehensive-analyze
- WHOIS domain analysis
- DNS and SSL verification
- Safe Browsing + AI analysis

// Standard analysis endpoint
POST /analyze
- Multi-step URL analysis
- LLM-powered assessment
- Balanced speed and depth

// Safe Browsing check
POST /safe-browsing-check
- Dedicated Google Safe Browsing
- Threat type classification
- Real-time protection

// Batch processing
POST /batch-analyze
- Multiple URL analysis
- Bulk operations support

// System status
GET /health
GET /api-status
- API health monitoring
- Configuration verification

// WebSocket connection
WS /ws/progress
- Real-time progress updates
- Live scan status
```

## 🎨 Styling Architecture

### Tailwind CSS Integration
- **Global Styles**: `index.css` imports Tailwind directives
- **Component Styles**: Tailwind classes for component styling
- **Custom Styles**: `App.module.css` for specific customizations

### Design System
- **Consistent Colors**: Tailwind color palette
- **Typography**: Standardized font sizes and weights
- **Spacing**: Consistent margin and padding scale
- **Responsive Design**: Mobile-first responsive approach

## ⚙️ Build Configuration

### Vite Configuration (`vite.config.js`)
```javascript
// Development server configuration
// Build optimization
// Plugin configuration
// Asset handling
```

### Tailwind Configuration (`tailwind.config.js`)
```javascript
// Custom theme configuration
// Plugin extensions
// Content paths
// Responsive breakpoints
```

### PostCSS Configuration (`postcss.config.js`)
```javascript
// Tailwind CSS processing
// CSS optimization
// Autoprefixer
```

## 📱 User Experience Flow

### Primary User Journey
1. **Landing**: User arrives at `SpotTheFakeApp.jsx`
2. **Input**: User enters URL in `ScannerForm.jsx`
3. **Processing**: `WizardScanner.jsx` manages scan workflow
4. **Progress**: `ProgressPanel.jsx` shows real-time updates
5. **Results**: `ResultsPanel.jsx` displays analysis results
6. **History**: `RecentScans.jsx` maintains scan history
7. **Comparison**: `ScanComparison.jsx` enables result comparison

### Component Interaction Flow
```
SpotTheFakeApp.jsx (Main Container)
    ├── Header.jsx
    ├── WizardScanner.jsx
    │   ├── ScannerForm.jsx
    │   ├── ProgressPanel.jsx
    │   └── ResultsPanel.jsx
    │       ├── ResultsCard.jsx
    │       └── ScanResult.jsx
    ├── RecentScans.jsx
    ├── ScanComparison.jsx
    └── Footer.jsx
```

## 🔄 State Management

### Component State
- **Local State**: useState for component-specific data
- **Props**: Data flow between parent and child components
- **Context**: Shared state for cross-component communication

### Data Flow
```
User Input → ScannerForm → WizardScanner → API Call → Results Display
```

## 🧪 Development Workflow

### Development Setup
```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Development Server
- **Port**: localhost:5173 (Vite default)
- **Hot Reload**: Automatic browser refresh
- **Fast Refresh**: React component state preservation

### Build Process
- **Bundling**: Vite-based bundling
- **Optimization**: CSS and JS minification
- **Assets**: Static asset optimization
- **Output**: `dist/` directory

## 📦 Dependencies

### Core Dependencies
```json
{
  "react": "^18.x",
  "react-dom": "^18.x",
  "prop-types": "^15.8.1"
}
```

### Development Dependencies
```json
{
  "@vitejs/plugin-react": "latest",
  "vite": "latest",
  "tailwindcss": "latest",
  "postcss": "latest",
  "autoprefixer": "latest"
}
```

## 🎯 Component Usage Guidelines

### UI Components
```jsx
// Button usage
import { Button } from './components/ui/button';
<Button variant="primary" onClick={handleClick}>
  Scan URL
</Button>

// Card usage
import { Card } from './components/ui/card';
<Card>
  <CardContent>Results content</CardContent>
</Card>
```

### Feature Components
```jsx
// Wizard Scanner
import { WizardScanner } from './components/WizardScanner';
<WizardScanner onScanComplete={handleResults} />

// Results Panel
import { ResultsPanel } from './components/ResultsPanel';
<ResultsPanel results={scanResults} />
```

## 🔒 Security Considerations

### Input Validation
- URL format validation
- Input sanitization
- XSS prevention

### API Security
- CORS configuration
- Request validation
- Error handling

## 📱 Responsive Design

### Breakpoints
- **Mobile**: < 640px
- **Tablet**: 640px - 1024px
- **Desktop**: > 1024px

### Responsive Features
- Adaptive layout
- Touch-friendly interfaces
- Mobile-optimized navigation

## 🚀 Performance Optimization

### React Optimization
- Component memoization
- Lazy loading
- Code splitting

### Asset Optimization
- Image optimization
- CSS purging
- Bundle analysis

## 🧪 Testing Strategy

### Component Testing
- Unit tests for individual components
- Props validation testing
- User interaction testing

### Integration Testing
- API integration testing
- User workflow testing
- Cross-browser compatibility

## 📈 Future Enhancements

### Planned Features
- **Dark Mode**: Theme switching capability
- **Internationalization**: Multi-language support
- **PWA**: Progressive Web App features
- **Offline Mode**: Offline functionality

### Performance Improvements
- **Virtual Scrolling**: For large result sets
- **Caching**: Client-side result caching
- **Prefetching**: Predictive data loading

---

**Last Updated**: 2025-08-31  
**Maintained By**: Sudarson Roy Pratihar  
**Framework Version**: React 18 + Vite