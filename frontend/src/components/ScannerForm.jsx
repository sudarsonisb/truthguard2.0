import React, { useState } from "react";
import { smartShieldScan, comprehensiveAnalyze, isValidUrl, formatUrl } from "../api/scanApi";

export default function ScannerForm({ setResults, setLoading, scanMode = "smart-shield" }) {
  const [input, setInput] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    
    if (!input.trim()) {
      setError("Please enter a URL to scan");
      return;
    }

    const formattedUrl = formatUrl(input.trim());
    
    if (!isValidUrl(formattedUrl)) {
      setError("Please enter a valid URL");
      return;
    }

    setLoading(true);
    
    try {
      let result;
      
      // Choose analysis method based on scan mode
      switch (scanMode) {
        case "smart-shield":
          result = await smartShieldScan(formattedUrl);
          break;
        case "comprehensive":
          result = await comprehensiveAnalyze(formattedUrl);
          break;
        default:
          result = await smartShieldScan(formattedUrl);
      }
      
      setResults(result);
    } catch (err) {
      console.error("Scan failed:", err);
      setError(err.message || "Scan failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="w-full max-w-md mb-6">
      <div className="mb-4">
        <input
          type="text"
          placeholder="Enter website URL (e.g., example.com or https://example.com)"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          className="w-full p-3 border rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        {error && (
          <p className="text-red-600 text-sm mt-1">{error}</p>
        )}
      </div>
      
      <button
        type="submit"
        className="w-full p-3 bg-blue-600 text-white font-semibold rounded hover:bg-blue-700 disabled:opacity-50"
        disabled={!input.trim()}
      >
        {scanMode === "comprehensive" ? "Deep Scan" : "Quick Scan"}
      </button>
      
      <div className="text-xs text-gray-500 mt-2 text-center">
        {scanMode === "smart-shield" && "⚡ Smart Shield: Ultra-fast analysis (&lt;1s)"}
        {scanMode === "comprehensive" && "🔍 Comprehensive: Deep analysis (10-30s)"}
      </div>
    </form>
  );
}
