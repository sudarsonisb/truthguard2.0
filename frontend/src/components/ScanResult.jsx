import React from "react";
import PropTypes from "prop-types";

const ScanResult = ({ result }) => {
  if (!result) return null;

  return (
    <div className="mt-6 p-4 bg-gray-100 rounded-lg shadow">
      <h2 className="text-lg font-semibold">Scan Result for {result.target}</h2>
      <p>
        Verdict: <strong>{result.verdict.toUpperCase()}</strong>
      </p>
      <p>Score: {result.score}</p>
      <p>Scan Type: {result.scan_type}</p>
      {result.pro_enabled && <p>Pro Add-on: Enabled</p>}

      {result.content_check && (
        <div className="mt-4 p-2 border rounded bg-white">
          <h3 className="font-semibold">TruthGuard Content Check</h3>
          <p>📰 News: {result.content_check.fake_news_score}</p>
          <p>🎥 Video: {result.content_check.deepfake_score}</p>
          <p>Verdict: {result.content_check.verdict}</p>
        </div>
      )}
    </div>
  );
};

ScanResult.propTypes = {
  result: PropTypes.shape({
    target: PropTypes.string.isRequired,
    verdict: PropTypes.string.isRequired,
    score: PropTypes.string.isRequired,
    scan_type: PropTypes.string.isRequired,
    pro_enabled: PropTypes.bool,
    content_check: PropTypes.shape({
      fake_news_score: PropTypes.string,
      deepfake_score: PropTypes.string,
      verdict: PropTypes.string,
    }),
  }),
};

export default ScanResult;
