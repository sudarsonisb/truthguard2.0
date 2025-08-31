import React from "react";
import PropTypes from "prop-types";

const RISK_LEVELS = {
  HIGH: "High",
};

export default function ResultsPanel({ result }) {
  if (!result) {
    return (
      <div>
        <h3 className="text-lg font-semibold mb-3">Scan Results</h3>
        <p className="text-sm text-gray-500">
          No scan yet. Enter a link and click <strong>Scan Now</strong>.
        </p>
      </div>
    );
  }

  const isHigh = result.risk === RISK_LEVELS.HIGH;

  return (
    <div>
      <h3 className="text-lg font-semibold mb-3">Scan Results</h3>

      <div className={`p-4 rounded-lg ${isHigh ? "bg-red-50 border-red-200 border" : "bg-green-50 border-green-200 border"}`}>
        <div className="flex items-center justify-between mb-2">
          <div>
            <p className="text-sm text-gray-600">URL</p>
            <p className="font-medium text-gray-800 truncate max-w-xs">{result.url}</p>
          </div>
          <div className="text-right">
            <p className={`font-bold ${isHigh ? "text-red-600" : "text-green-600"}`}>{isHigh ? "High Risk" : "Low Risk"}</p>
            <p className="text-sm text-gray-600">{result.score}</p>
          </div>
        </div>

        <div className="mt-3">
          <p className="text-sm font-semibold">Categories</p>
          <div className="mt-2 flex gap-2 flex-wrap">
            {result.categories.map((c) => (
              <span key={c} className="text-xs px-2 py-1 bg-gray-100 rounded">{c}</span>
            ))}
          </div>
        </div>

        <div className="mt-3">
          <p className="text-sm font-semibold mb-2">Explainability</p>
          <ul className="list-disc list-inside text-sm text-gray-700">
            {result.reasons.map((r) => (
              <li key={r}>{r}</li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}

ResultsPanel.propTypes = {
  result: PropTypes.shape({
    risk: PropTypes.string.isRequired,
    url: PropTypes.string.isRequired,
    score: PropTypes.string.isRequired,
    categories: PropTypes.arrayOf(PropTypes.string).isRequired,
    reasons: PropTypes.arrayOf(PropTypes.string).isRequired,
  }),
};
