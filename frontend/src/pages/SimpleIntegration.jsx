import React, { useState, useEffect } from 'react';
import { smartShieldScan, comprehensiveAnalyze, healthCheck, apiStatus, isValidUrl, formatUrl } from '../api/scanApi';
import ScannerForm from '../components/ScannerForm';
import ResultsCard from '../components/ResultsCard';

/**
 * Simple Integration Test Component
 * Author: Sudarson Roy Pratihar
 * 
 * Basic component to test API integration with the backend
 */
export default function SimpleIntegration() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [apiHealth, setApiHealth] = useState(null);
  const [selectedMode, setSelectedMode] = useState('smart-shield');

  // Check API health on component mount
  useEffect(() => {
    const checkHealth = async () => {
      try {
        const health = await healthCheck();
        setApiHealth(health);
      } catch (error) {
        console.error('Health check failed:', error);
        setApiHealth({ status: 'unhealthy', error: error.message });
      }
    };
    
    checkHealth();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            Spot-Fake URL Analyzer
          </h1>
          <p className="text-lg text-gray-600">
            Test the integrated frontend-backend API connection
          </p>
        </div>

        {/* API Status */}
        <div className="max-w-2xl mx-auto mb-8">
          <div className="bg-white p-4 rounded-lg shadow">
            <h2 className="text-lg font-semibold mb-2">🔗 API Status</h2>
            {apiHealth ? (
              <div className="space-y-2">
                <div className="flex items-center">
                  <span className={`inline-block w-3 h-3 rounded-full mr-2 ${
                    apiHealth.status === 'healthy' ? 'bg-green-500' : 'bg-red-500'
                  }`}></span>
                  <span className="font-medium">
                    {apiHealth.status === 'healthy' ? 'Connected' : 'Disconnected'}
                  </span>
                </div>
                {apiHealth.gemini_configured && (
                  <p className="text-sm text-green-600">
                    ✅ Gemini AI: {apiHealth.gemini_model}
                  </p>
                )}
                {apiHealth.safe_browsing_configured && (
                  <p className="text-sm text-green-600">
                    ✅ Safe Browsing: Configured
                  </p>
                )}
                {apiHealth.whois_enabled && (
                  <p className="text-sm text-green-600">
                    ✅ WHOIS Analysis: Enabled
                  </p>
                )}
                {apiHealth.error && (
                  <p className="text-sm text-red-600">
                    ❌ Error: {apiHealth.error}
                  </p>
                )}
              </div>
            ) : (
              <p className="text-gray-500">Checking API status...</p>
            )}
          </div>
        </div>

        {/* Scan Mode Selection */}
        <div className="max-w-2xl mx-auto mb-8">
          <div className="bg-white p-4 rounded-lg shadow">
            <h2 className="text-lg font-semibold mb-4">📊 Scan Mode</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div 
                className={`p-4 border rounded-lg cursor-pointer transition ${
                  selectedMode === 'smart-shield' 
                    ? 'border-blue-500 bg-blue-50' 
                    : 'border-gray-300 hover:border-gray-400'
                }`}
                onClick={() => setSelectedMode('smart-shield')}
              >
                <h3 className="font-medium">⚡ Smart Shield</h3>
                <p className="text-sm text-gray-600">
                  Ultra-fast analysis (&lt;1s) with caching
                </p>
              </div>
              <div 
                className={`p-4 border rounded-lg cursor-pointer transition ${
                  selectedMode === 'comprehensive' 
                    ? 'border-blue-500 bg-blue-50' 
                    : 'border-gray-300 hover:border-gray-400'
                }`}
                onClick={() => setSelectedMode('comprehensive')}
              >
                <h3 className="font-medium">🔍 Insight Shield</h3>
                <p className="text-sm text-gray-600">
                  Deep analysis (10-30s) with WHOIS, DNS, SSL
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Scanner Form */}
        <div className="flex justify-center mb-8">
          <ScannerForm 
            setResults={setResults} 
            setLoading={setLoading}
            scanMode={selectedMode}
          />
        </div>

        {/* Loading State */}
        {loading && (
          <div className="flex justify-center mb-8">
            <div className="bg-white p-6 rounded-lg shadow text-center">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto mb-4"></div>
              <p className="text-gray-600">
                {selectedMode === 'smart-shield' 
                  ? 'Running Smart Shield analysis...' 
                  : 'Performing comprehensive analysis...'}
              </p>
            </div>
          </div>
        )}

        {/* Results */}
        {results && !loading && (
          <div className="flex justify-center">
            <ResultsCard results={results} />
          </div>
        )}

        {/* Test URLs */}
        <div className="max-w-2xl mx-auto mt-12">
          <div className="bg-white p-4 rounded-lg shadow">
            <h2 className="text-lg font-semibold mb-4">🧪 Test URLs</h2>
            <div className="space-y-2 text-sm">
              <p><strong>Safe URLs:</strong></p>
              <ul className="list-disc list-inside text-gray-600 space-y-1">
                <li>google.com</li>
                <li>github.com</li>
                <li>wikipedia.org</li>
              </ul>
              <p className="mt-4"><strong>Test URLs (Google's official test URLs):</strong></p>
              <ul className="list-disc list-inside text-gray-600 space-y-1">
                <li>malware.testing.google.test/testing/malware/</li>
                <li>phishing.testing.google.test/testing/phishing/</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}