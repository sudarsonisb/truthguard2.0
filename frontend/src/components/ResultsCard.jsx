import React from "react";
import { getRiskLevelColor, getSafetyRatingColor } from "../api/scanApi";

export default function ResultsCard({ results }) {
  if (!results) return null;

  const {
    url,
    overall_safety_rating,
    risk_level,
    confidence_level,
    step_results = [],
    security_indicators = [],
    recommendations = [],
    timestamp
  } = results;

  // Get color classes for display
  const safetyColor = getSafetyRatingColor(overall_safety_rating);
  const riskColor = getRiskLevelColor(risk_level);

  // Calculate response time if available
  const responseTime = step_results.find(step => 
    step.analysis?.response_time
  )?.analysis?.response_time;

  return (
    <div className="w-full max-w-2xl bg-white p-6 rounded-lg shadow-lg">
      {/* Header */}
      <div className="border-b pb-4 mb-4">
        <h2 className="text-2xl font-bold mb-2">Scan Results</h2>
        <p className="text-gray-600 break-all">{url}</p>
        {responseTime && (
          <p className="text-xs text-gray-500 mt-1">
            ⚡ Analysis completed in {responseTime.toFixed(3)}s
          </p>
        )}
      </div>

      {/* Safety Overview */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div className="text-center p-4 bg-gray-50 rounded">
          <h3 className="text-sm font-semibold text-gray-600 mb-1">Safety Rating</h3>
          <p className={`text-lg font-bold ${safetyColor}`}>
            {overall_safety_rating || 'Unknown'}
          </p>
        </div>
        
        <div className="text-center p-4 bg-gray-50 rounded">
          <h3 className="text-sm font-semibold text-gray-600 mb-1">Risk Level</h3>
          <p className={`text-lg font-bold ${riskColor}`}>
            {risk_level || 'Unknown'}
          </p>
        </div>
        
        <div className="text-center p-4 bg-gray-50 rounded">
          <h3 className="text-sm font-semibold text-gray-600 mb-1">Confidence</h3>
          <p className="text-lg font-bold text-blue-600">
            {confidence_level || 'Unknown'}
          </p>
        </div>
      </div>

      {/* Security Indicators */}
      {security_indicators.length > 0 && (
        <div className="mb-6">
          <h3 className="text-lg font-semibold mb-3">🚨 Security Issues</h3>
          <div className="space-y-2">
            {security_indicators.map((indicator, index) => (
              <div key={index} className="bg-red-50 border-l-4 border-red-400 p-3 rounded">
                <div className="flex items-center mb-1">
                  <span className={`text-sm font-medium ${
                    indicator.severity === 'HIGH' ? 'text-red-800' : 
                    indicator.severity === 'MEDIUM' ? 'text-yellow-800' : 
                    'text-orange-800'
                  }`}>
                    {indicator.severity} - {indicator.indicator}
                  </span>
                </div>
                <p className="text-sm text-gray-700">{indicator.details}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Analysis Steps */}
      {step_results.length > 0 && (
        <div className="mb-6">
          <h3 className="text-lg font-semibold mb-3">🔍 Analysis Details</h3>
          <div className="space-y-3">
            {step_results.map((step, index) => (
              <div key={index} className="border rounded p-4">
                <div className="flex items-center justify-between mb-2">
                  <h4 className="font-medium capitalize">
                    {step.step.replace(/_/g, ' ')}
                  </h4>
                  <span className={`text-sm px-2 py-1 rounded ${
                    step.risk_level === 'HIGH' ? 'bg-red-100 text-red-800' :
                    step.risk_level === 'MEDIUM' ? 'bg-yellow-100 text-yellow-800' :
                    'bg-green-100 text-green-800'
                  }`}>
                    {step.risk_level}
                  </span>
                </div>
                
                {/* Findings */}
                {step.findings && step.findings.length > 0 && (
                  <div className="mb-2">
                    <ul className="text-sm text-gray-700 space-y-1">
                      {step.findings.map((finding, findingIndex) => (
                        <li key={findingIndex} className="flex items-start">
                          <span className="text-blue-500 mr-2">•</span>
                          {finding}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
                
                {/* Analysis Methods (for Smart Shield) */}
                {step.analysis?.analysis_methods && (
                  <div className="mt-2">
                    <p className="text-xs text-gray-600">
                      Methods: {step.analysis.analysis_methods.join(', ')}
                    </p>
                  </div>
                )}
                
                {/* Cache Info */}
                {step.analysis?.cache_hit !== undefined && (
                  <div className="mt-2">
                    <p className="text-xs text-gray-600">
                      {step.analysis.cache_hit ? '⚡ Cache hit' : '🔄 Fresh analysis'}
                    </p>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendations */}
      {recommendations.length > 0 && (
        <div className="mb-4">
          <h3 className="text-lg font-semibold mb-3">💡 Recommendations</h3>
          <div className="bg-blue-50 border-l-4 border-blue-400 p-4 rounded">
            <ul className="space-y-2">
              {recommendations.map((rec, index) => (
                <li key={index} className="flex items-start">
                  <span className="text-blue-500 mr-2">✓</span>
                  <span className="text-blue-800">{rec}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}

      {/* Timestamp */}
      {timestamp && (
        <div className="text-xs text-gray-500 text-center">
          Analyzed on {new Date(timestamp).toLocaleString()}
        </div>
      )}
    </div>
  );
}
