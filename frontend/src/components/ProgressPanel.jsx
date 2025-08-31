import React from "react";

export default function ProgressPanel({ steps = [] }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-3">Progress</h3>
      <div className="h-40 overflow-auto progress-scroll p-2 border border-gray-100 rounded">
        <ul className="space-y-2">
          {steps.length === 0 && <li className="text-sm text-gray-400">No tasks yet — start a scan to see progress.</li>}
          {steps.map((s, i) => (
            <li key={i} className="flex items-center gap-3 bg-gray-50 px-3 py-2 rounded">
              <span className="w-2 h-2 rounded-full bg-indigo-500 inline-block" />
              <span className="text-sm text-gray-700">{s}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
