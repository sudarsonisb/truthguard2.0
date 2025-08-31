import { useState } from "react";
import SpotTheFakeApp from "./pages/SpotTheFakeApp";
import SimpleIntegration from "./pages/SimpleIntegration";

export default function App() {
  const [currentView, setCurrentView] = useState("simple");

  return (
    <div>
      {/* Navigation */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-4">
              <h1 className="text-xl font-bold text-blue-600">Spot-Fake</h1>
              <span className="text-sm text-gray-500">URL Safety Analyzer</span>
            </div>
            <div className="flex space-x-2">
              <button
                onClick={() => setCurrentView("simple")}
                className={`px-4 py-2 rounded-lg text-sm font-medium transition ${
                  currentView === "simple"
                    ? "bg-blue-600 text-white"
                    : "bg-gray-100 text-gray-700 hover:bg-gray-200"
                }`}
              >
                Simple Integration
              </button>
              <button
                onClick={() => setCurrentView("wizard")}
                className={`px-4 py-2 rounded-lg text-sm font-medium transition ${
                  currentView === "wizard"
                    ? "bg-blue-600 text-white"
                    : "bg-gray-100 text-gray-700 hover:bg-gray-200"
                }`}
              >
                Wizard Interface
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Content */}
      {currentView === "simple" && <SimpleIntegration />}
      {currentView === "wizard" && <SpotTheFakeApp />}
    </div>
  );
}
