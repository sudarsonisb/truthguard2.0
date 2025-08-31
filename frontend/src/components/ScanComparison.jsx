import React from "react";

const ScanComparison = () => {
  const rows = [
    { mode: "QuickScan", speed: "⚡ Fast", accuracy: "Medium", explainability: "Low", cost: "Free" },
    { mode: "QuickScan + Pro", speed: "⚡ Fast", accuracy: "High", explainability: "Medium", cost: "Paid" },
    { mode: "DeepScan", speed: "⏳ Slower", accuracy: "High", explainability: "Low/Medium", cost: "Free" },
    { mode: "DeepScan + Pro", speed: "⏳ Slower", accuracy: "Very High", explainability: "High", cost: "Paid" },
  ];

  return (
    <div className="overflow-x-auto mt-4">
      <table className="min-w-full border border-gray-300 rounded-lg">
        <thead>
          <tr className="bg-gray-100">
            <th className="px-4 py-2 border">Mode</th>
            <th className="px-4 py-2 border">Speed</th>
            <th className="px-4 py-2 border">Accuracy</th>
            <th className="px-4 py-2 border">Explainability</th>
            <th className="px-4 py-2 border">Cost</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.mode} className="text-center border-t border-gray-300">
              <td className="px-4 py-2">{row.mode}</td>
              <td className="px-4 py-2">{row.speed}</td>
              <td className="px-4 py-2">{row.accuracy}</td>
              <td className="px-4 py-2">{row.explainability}</td>
              <td className="px-4 py-2">{row.cost}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default ScanComparison;
