import React from "react";
import PropTypes from "prop-types";

const STATUSES = {
  SAFE: "Safe",
};

export default function RecentScans({ items = [] }) {
  return (
    <div>
      <table className="w-full text-sm">
        <thead>
          <tr className="text-left text-gray-500">
            <th className="pb-2">Link</th>
            <th className="pb-2">Status</th>
            <th className="pb-2">Date</th>
            <th className="pb-2">Risk Score</th>
          </tr>
        </thead>
        <tbody>
          {items.map((it, idx) => (
            <tr key={idx} className="border-t">
              <td className="py-3">{it.link}</td>
              <td className="py-3">
                {it.status === STATUSES.SAFE ? (
                  <span className="text-green-600 font-medium">✅ {it.status}</span>
                ) : (
                  <span className="text-red-600 font-medium">❌ {it.status}</span>
                )}
              </td>
              <td className="py-3">{it.date}</td>
              <td className="py-3">{it.score}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

RecentScans.propTypes = {
  items: PropTypes.arrayOf(
    PropTypes.shape({
      link: PropTypes.string.isRequired,
      status: PropTypes.string.isRequired,
      date: PropTypes.string.isRequired,
      score: PropTypes.string.isRequired,
    })
  ),
};
