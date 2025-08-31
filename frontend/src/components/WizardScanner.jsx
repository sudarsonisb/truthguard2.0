import { useState } from "react";

export default function WizardScanner() {
  const [step, setStep] = useState(1);
  const [selectedType, setSelectedType] = useState("website");
  const [website, setWebsite] = useState("");
  const [appName, setAppName] = useState("");
  const [appDetails, setAppDetails] = useState("");
  const [scanResult, setScanResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleNext = () => {
    if (step === 2) {
      // simulate scan
      setStep(3);
      setLoading(true);
      setTimeout(() => {
        setLoading(false);
        setScanResult({
          status: "Safe",
          detail: `No suspicious activity detected for your ${
            selectedType === "website" ? "website" : "app"
          }.`,
        });
        setStep(4);
      }, 2000);
    } else {
      setStep(step + 1);
    }
  };

  const handlePrev = () => setStep(step - 1);

  const typeButtons = [
    { key: "website", label: "Website" },
    { key: "desktop", label: "Desktop App" },
    { key: "mobile", label: "Mobile App" },
  ];

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-b from-gray-100 to-gray-50 font-inter px-4">
      <div className="w-full max-w-xl bg-white rounded-2xl shadow-2xl p-8">
        <h1 className="text-2xl font-bold text-gray-800 mb-2 flex items-center gap-2">
          🔍 SpotTheFake
        </h1>
        <p className="text-gray-500 mb-6">
          Step {step} of 4 – Identify if a website or app is suspicious
        </p>

        {/* Step 1 */}
        {step === 1 && (
          <>
            <label className="block mb-2 font-semibold text-gray-700">
              Select Type:
            </label>
            <div className="flex gap-3 mb-5">
              {typeButtons.map((type) => (
                <button
                  key={type.key}
                  onClick={() => setSelectedType(type.key)}
                  className={`px-4 py-2 rounded-lg font-medium transition-all border ${
                    selectedType === type.key
                      ? "bg-gradient-to-r from-blue-500 to-purple-600 text-white border-transparent shadow-lg"
                      : "bg-white text-gray-700 border-gray-300 hover:shadow-md hover:bg-gray-50"
                  }`}
                >
                  {type.label}
                </button>
              ))}
            </div>

            {selectedType === "website" && (
              <div className="space-y-4">
                <input
                  type="text"
                  value={website}
                  onChange={(e) => setWebsite(e.target.value)}
                  placeholder="https://example.com"
                  className="w-full p-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
                />
              </div>
            )}

            {(selectedType === "desktop" || selectedType === "mobile") && (
              <div className="space-y-4">
                <input
                  type="text"
                  value={appName}
                  onChange={(e) => setAppName(e.target.value)}
                  placeholder="App Name"
                  className="w-full p-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
                />
                <input
                  type="text"
                  value={appDetails}
                  onChange={(e) => setAppDetails(e.target.value)}
                  placeholder={
                    selectedType === "desktop"
                      ? "Download link / installer"
                      : "Store link / APK info"
                  }
                  className="w-full p-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
                />
              </div>
            )}
          </>
        )}

        {/* Step 2: Confirm */}
        {step === 2 && (
          <div className="space-y-4 p-4 bg-gray-50 rounded-lg shadow-inner">
            <p>
              <span className="font-semibold">Type:</span>{" "}
              {selectedType === "website"
                ? "Website"
                : selectedType === "desktop"
                ? "Desktop App"
                : "Mobile App"}
            </p>
            {selectedType === "website" && (
              <p>
                <span className="font-semibold">Website:</span> {website}
              </p>
            )}
            {(selectedType === "desktop" || selectedType === "mobile") && (
              <>
                <p>
                  <span className="font-semibold">App Name:</span> {appName}
                </p>
                <p>
                  <span className="font-semibold">Details:</span> {appDetails}
                </p>
              </>
            )}
          </div>
        )}

        {/* Step 3: Scanning */}
        {step === 3 && (
          <div className="flex flex-col items-center justify-center py-8">
            <div className="animate-spin rounded-full h-16 w-16 border-4 border-t-blue-500 border-r-purple-500 mb-4"></div>
            <p className="text-gray-700 font-semibold text-lg">Scanning...</p>
          </div>
        )}

        {/* Step 4: Result */}
        {step === 4 && scanResult && (
          <div className="p-6 bg-green-50 border-l-4 border-green-400 rounded-lg shadow-md">
            <p className="text-lg font-semibold text-green-700">
              Status: {scanResult.status}
            </p>
            <p className="text-gray-700 mt-2">{scanResult.detail}</p>
          </div>
        )}

        {/* Navigation Buttons */}
        <div className="flex justify-between mt-6">
          {step > 1 && step < 4 && (
            <button
              onClick={handlePrev}
              className="px-5 py-2 rounded-lg bg-gray-100 text-gray-700 hover:bg-gray-200 transition"
            >
              ← Back
            </button>
          )}
          {step < 4 && (
            <button
              onClick={handleNext}
              className="ml-auto px-5 py-2 rounded-lg bg-gradient-to-r from-blue-500 to-purple-600 text-white font-semibold shadow hover:shadow-lg transition"
            >
              {step === 2 ? "Scan →" : "Next →"}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
