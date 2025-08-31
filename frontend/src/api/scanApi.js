/**
 * Spot-Fake Frontend API Integration
 * Author: Sudarson Roy Pratihar
 * 
 * Comprehensive API client for connecting frontend with the FastAPI backend.
 * Includes all analysis endpoints with proper error handling and TypeScript-like JSDoc.
 */

// API Configuration
const API_BASE_URL = 'http://localhost:8000';
const DEFAULT_TIMEOUT = 30000; // 30 seconds

/**
 * Enhanced fetch wrapper with timeout and error handling
 * @param {string} url - API endpoint URL
 * @param {Object} options - Fetch options
 * @param {number} timeout - Request timeout in milliseconds
 * @returns {Promise<Response>} - Fetch response
 */
async function fetchWithTimeout(url, options = {}, timeout = DEFAULT_TIMEOUT) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      }
    });
    
    clearTimeout(timeoutId);
    return response;
  } catch (error) {
    clearTimeout(timeoutId);
    if (error.name === 'AbortError') {
      throw new Error('Request timeout');
    }
    throw error;
  }
}

/**
 * Handle API response with proper error checking
 * @param {Response} response - Fetch response
 * @returns {Promise<Object>} - Parsed JSON response
 */
async function handleResponse(response) {
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
    throw new Error(`API Error (${response.status}): ${errorData.detail || response.statusText}`);
  }
  return response.json();
}

// ============================================================================
// PRIMARY ANALYSIS ENDPOINTS
// ============================================================================

/**
 * Smart Shield - Ultra-fast URL analysis (<1s)
 * Ideal for quick safety checks with caching and rule-based classifiers
 * @param {string} url - URL to analyze
 * @param {string} context - Optional context about the URL
 * @returns {Promise<Object>} - Smart Shield analysis result
 */
export async function smartShieldScan(url, context = null) {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/smart-shield`, {
      method: 'POST',
      body: JSON.stringify({ url, context })
    }, 5000); // 5 second timeout for quick scan
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`Smart Shield scan failed: ${error.message}`);
  }
}

/**
 * Comprehensive Analysis - Deep URL analysis (10-30s)
 * Advanced analysis with WHOIS, DNS, SSL, Safe Browsing, and LLM intelligence
 * @param {string} url - URL to analyze
 * @param {string} context - Optional context about the URL
 * @returns {Promise<Object>} - Comprehensive analysis result
 */
export async function comprehensiveAnalyze(url, context = null) {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/comprehensive-analyze`, {
      method: 'POST',
      body: JSON.stringify({ url, context })
    }, 45000); // 45 second timeout for comprehensive scan
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`Comprehensive analysis failed: ${error.message}`);
  }
}

/**
 * Standard URL Analysis - Multi-step analysis with LLM
 * Balanced analysis between speed and depth
 * @param {string} url - URL to analyze
 * @param {string} context - Optional context about the URL
 * @returns {Promise<Object>} - Analysis result
 */
export async function analyzeUrl(url, context = null) {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/analyze`, {
      method: 'POST',
      body: JSON.stringify({ url, context })
    }, 20000); // 20 second timeout for standard scan
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`URL analysis failed: ${error.message}`);
  }
}

/**
 * Safe Browsing Check - Google Safe Browsing API check
 * Dedicated endpoint for Google Safe Browsing threat detection
 * @param {string} url - URL to check
 * @returns {Promise<Object>} - Safe Browsing result
 */
export async function safeBrowsingCheck(url) {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/safe-browsing-check`, {
      method: 'POST',
      body: JSON.stringify({ url })
    }, 10000); // 10 second timeout
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`Safe Browsing check failed: ${error.message}`);
  }
}

// ============================================================================
// BATCH PROCESSING
// ============================================================================

/**
 * Batch URL Analysis - Analyze multiple URLs
 * Process multiple URLs in a single request
 * @param {string[]} urls - Array of URLs to analyze
 * @returns {Promise<Object>} - Batch analysis results
 */
export async function batchAnalyze(urls) {
  try {
    if (!Array.isArray(urls) || urls.length === 0) {
      throw new Error('URLs must be a non-empty array');
    }
    
    const response = await fetchWithTimeout(`${API_BASE_URL}/batch-analyze`, {
      method: 'POST',
      body: JSON.stringify(urls)
    }, 60000); // 60 second timeout for batch processing
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`Batch analysis failed: ${error.message}`);
  }
}

// ============================================================================
// STATUS AND HEALTH ENDPOINTS
// ============================================================================

/**
 * Health Check - Verify API health and configuration
 * @returns {Promise<Object>} - Health status
 */
export async function healthCheck() {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/health`, {
      method: 'GET'
    }, 5000);
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`Health check failed: ${error.message}`);
  }
}

/**
 * API Status - Detailed API configuration status
 * @returns {Promise<Object>} - Detailed API status
 */
export async function apiStatus() {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/api-status`, {
      method: 'GET'
    }, 5000);
    
    return await handleResponse(response);
  } catch (error) {
    throw new Error(`API status check failed: ${error.message}`);
  }
}

// ============================================================================
// WEBSOCKET CONNECTION
// ============================================================================

/**
 * Create WebSocket connection for real-time progress updates
 * @param {function} onMessage - Callback for progress messages
 * @param {function} onError - Callback for errors
 * @param {function} onClose - Callback for connection close
 * @returns {WebSocket} - WebSocket instance
 */
export function createProgressWebSocket(onMessage, onError = null, onClose = null) {
  try {
    const wsUrl = API_BASE_URL.replace('http://', 'ws://').replace('https://', 'wss://');
    const ws = new WebSocket(`${wsUrl}/ws/progress`);
    
    ws.onmessage = (event) => {
      if (onMessage) onMessage(event.data);
    };
    
    ws.onerror = (error) => {
      console.error('WebSocket error:', error);
      if (onError) onError(error);
    };
    
    ws.onclose = (event) => {
      console.log('WebSocket connection closed:', event);
      if (onClose) onClose(event);
    };
    
    return ws;
  } catch (error) {
    throw new Error(`WebSocket connection failed: ${error.message}`);
  }
}

// ============================================================================
// LEGACY COMPATIBILITY
// ============================================================================

/**
 * Legacy scan function for backward compatibility
 * @deprecated Use smartShieldScan or comprehensiveAnalyze instead
 * @param {Object} data - Legacy scan request data
 * @returns {Promise<Object>} - Scan result
 */
export async function scanSite(data) {
  console.warn('scanSite is deprecated. Use smartShieldScan or comprehensiveAnalyze instead.');
  
  try {
    // Map legacy data to new format
    const url = data.url;
    const context = `Legacy scan: ${data.appName || 'Unknown'}, Mode: ${data.scanMode || 'Unknown'}`;
    
    // Use Smart Shield for quick scans, Comprehensive for detailed scans
    if (data.scanMode === 'quick' || data.scanMode === 'smart-shield') {
      return await smartShieldScan(url, context);
    } else {
      return await comprehensiveAnalyze(url, context);
    }
  } catch (error) {
    throw new Error(`Legacy scan failed: ${error.message}`);
  }
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Validate URL format
 * @param {string} url - URL to validate
 * @returns {boolean} - True if URL is valid
 */
export function isValidUrl(url) {
  try {
    new URL(url.startsWith('http') ? url : `https://${url}`);
    return true;
  } catch {
    return false;
  }
}

/**
 * Format URL for analysis
 * @param {string} url - Raw URL input
 * @returns {string} - Formatted URL
 */
export function formatUrl(url) {
  const trimmed = url.trim();
  return trimmed.startsWith('http') ? trimmed : `https://${trimmed}`;
}

/**
 * Extract risk level color for UI display
 * @param {string} riskLevel - Risk level (HIGH, MEDIUM, LOW)
 * @returns {string} - CSS color class
 */
export function getRiskLevelColor(riskLevel) {
  const colors = {
    'HIGH': 'text-red-600',
    'MEDIUM': 'text-yellow-600', 
    'LOW': 'text-green-600'
  };
  return colors[riskLevel?.toUpperCase()] || 'text-gray-600';
}

/**
 * Extract safety rating color for UI display
 * @param {string} safetyRating - Safety rating (SAFE, SUSPICIOUS, MALICIOUS)
 * @returns {string} - CSS color class
 */
export function getSafetyRatingColor(safetyRating) {
  const colors = {
    'SAFE': 'text-green-600',
    'SUSPICIOUS': 'text-yellow-600',
    'MALICIOUS': 'text-red-600'
  };
  return colors[safetyRating?.toUpperCase()] || 'text-gray-600';
}

// ============================================================================
// EXPORTS
// ============================================================================

export default {
  // Primary Analysis
  smartShieldScan,
  comprehensiveAnalyze,
  analyzeUrl,
  safeBrowsingCheck,
  
  // Batch Processing
  batchAnalyze,
  
  // Status
  healthCheck,
  apiStatus,
  
  // WebSocket
  createProgressWebSocket,
  
  // Legacy
  scanSite,
  
  // Utilities
  isValidUrl,
  formatUrl,
  getRiskLevelColor,
  getSafetyRatingColor
};
