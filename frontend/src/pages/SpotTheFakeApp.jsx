import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Checkbox } from "@/components/ui/checkbox";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { ThumbsUp, ThumbsDown, Loader2 } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import { smartShieldScan, comprehensiveAnalyze, isValidUrl, formatUrl, getRiskLevelColor, getSafetyRatingColor } from "../api/scanApi";
import ResultsCard from "../components/ResultsCard";

export default function SpotTheFakeApp() {
  const [step, setStep] = useState(1);
  const [loading, setLoading] = useState(false);
  const [scanResults, setScanResults] = useState(null);
  const [error, setError] = useState("");
  const [form, setForm] = useState({
    appType: "web",
    url: "",
    appName: "",
    downloadUrl: "",
    scanMode: "smart-shield",
    proAddon: false,
    truthGuard: false,
    feedback: null,
  });

  const nextStep = () => setStep((s) => Math.min(s + 1, 4));
  const prevStep = () => setStep((s) => Math.max(s - 1, 1));

  // Perform the actual scan
  const performScan = async () => {
    setError("");
    setScanResults(null);
    setLoading(true);

    try {
      let url;
      if (form.appType === "web") {
        url = form.url;
      } else {
        url = form.downloadUrl; // Use download URL for apps
      }

      if (!url) {
        setError("Please provide a URL to scan");
        return;
      }

      const formattedUrl = formatUrl(url);
      if (!isValidUrl(formattedUrl)) {
        setError("Please enter a valid URL");
        return;
      }

      let result;
      const context = `App type: ${form.appType}, Name: ${form.appName || 'N/A'}, Pro Add-on: ${form.proAddon}, User feedback: ${form.feedback || 'N/A'}`;
      
      // Choose analysis method based on scan mode
      if (form.scanMode === "smart-shield" || form.scanMode === "quick") {
        result = await smartShieldScan(formattedUrl, context);
      } else {
        result = await comprehensiveAnalyze(formattedUrl, context);
      }
      
      setScanResults(result);
      nextStep(); // Move to results step
    } catch (err) {
      console.error("Scan failed:", err);
      setError(err.message || "Scan failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar */}
      <div className="w-64 bg-white shadow-lg p-6 flex flex-col justify-between">
        <div>
          <h1 className="text-2xl font-bold mb-6 text-blue-600">Spot the Fake</h1>
          <nav className="space-y-4">
            {["Enter Type", "Select Scan Mode", "Content Authenticity", "Results"].map(
              (label, idx) => (
                <div
                  key={idx}
                  className={`flex items-center space-x-2 p-2 rounded-lg cursor-pointer transition ${
                    step === idx + 1
                      ? "bg-blue-100 text-blue-700 font-semibold"
                      : "text-gray-600 hover:bg-gray-100"
                  }`}
                  onClick={() => setStep(idx + 1)}
                >
                  <span className="w-6 h-6 flex items-center justify-center rounded-full border border-gray-300 text-xs">
                    {idx + 1}
                  </span>
                  <span>{label}</span>
                </div>
              )
            )}
          </nav>
        </div>
        <div className="space-y-2 text-sm text-gray-500">
          <div>⚙️ Settings</div>
          <div>❓ Help / About</div>
        </div>
      </div>

      {/* Main Panel */}
      <div className="flex-1 p-10 overflow-y-auto">
        <AnimatePresence mode="wait">
          {/* Step 1: Select Type */}
          {step === 1 && (
            <motion.div
              key="step1"
              initial={{ opacity: 0, x: 50 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -50 }}
              transition={{ duration: 0.3 }}
            >
              <Card className="max-w-xl mx-auto">
                <CardHeader>
                  <CardTitle>Step 1 of 4: Select Type</CardTitle>
                </CardHeader>
                <CardContent className="space-y-6">
                  {/* Type selection */}
                  <div className="flex space-x-4">
                    {[
                      { value: "web", label: "Website / Web App" },
                      { value: "mobile", label: "Mobile App" },
                      { value: "desktop", label: "Desktop App" },
                    ].map((type) => (
                      <div
                        key={type.value}
                        onClick={() => setForm({ ...form, appType: type.value })}
                        className={`flex-1 cursor-pointer border rounded-lg p-4 text-center transition ${
                          form.appType === type.value
                            ? "bg-blue-600 text-white border-blue-600"
                            : "bg-white text-gray-700 hover:bg-gray-100 border-gray-300"
                        }`}
                      >
                        {type.label}
                      </div>
                    ))}
                  </div>

                  {/* Dynamic inputs */}
                  {form.appType === "web" && (
                    <Input
                      placeholder="Website URL (e.g., https://example.com)"
                      value={form.url}
                      onChange={(e) => setForm({ ...form, url: e.target.value })}
                    />
                  )}
                  {(form.appType === "mobile" || form.appType === "desktop") && (
                    <>
                      <Input
                        placeholder="App / Package Name"
                        value={form.appName}
                        onChange={(e) => setForm({ ...form, appName: e.target.value })}
                      />
                      <Input
                        placeholder="Download URL"
                        value={form.downloadUrl}
                        onChange={(e) => setForm({ ...form, downloadUrl: e.target.value })}
                      />
                    </>
                  )}

                  <Button className="w-full" onClick={nextStep}>
                    Next →
                  </Button>
                </CardContent>
              </Card>
            </motion.div>
          )}

          {/* Step 2: Scan Mode */}
          {step === 2 && (
            <motion.div
              key="step2"
              initial={{ opacity: 0, x: 50 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -50 }}
              transition={{ duration: 0.3 }}
            >
              <Card className="max-w-2xl mx-auto">
                <CardHeader>
                  <CardTitle>Step 2 of 4: Select Scan Mode</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <RadioGroup
                    value={form.scanMode}
                    onValueChange={(v) => setForm({ ...form, scanMode: v })}
                  >
                    <div className="flex items-center space-x-2 p-3 border rounded hover:bg-gray-50">
                      <RadioGroupItem value="smart-shield" id="smart-shield" />
                      <div className="flex-1">
                        <label htmlFor="smart-shield" className="font-medium cursor-pointer">
                          ⚡ Smart Shield – Ultra-fast analysis (&lt;1s)
                        </label>
                        <p className="text-sm text-gray-600">
                          Quick safety check with caching and rule-based detection
                        </p>
                      </div>
                    </div>
                    <div className="flex items-center space-x-2 p-3 border rounded hover:bg-gray-50">
                      <RadioGroupItem value="comprehensive" id="comprehensive" />
                      <div className="flex-1">
                        <label htmlFor="comprehensive" className="font-medium cursor-pointer">
                          🔍 Insight Shield – Deep analysis (10-30s)
                        </label>
                        <p className="text-sm text-gray-600">
                          Comprehensive analysis with WHOIS, DNS, SSL, Safe Browsing, and AI
                        </p>
                      </div>
                    </div>
                  </RadioGroup>

                  <div className="flex items-center space-x-2 p-3 border rounded bg-blue-50">
                    <Checkbox
                      checked={form.proAddon}
                      onCheckedChange={(v) => setForm({ ...form, proAddon: v })}
                    />
                    <div className="flex-1">
                      <label className="font-medium cursor-pointer">
                        🤖 Pro Add-on (GenAI Reasoning) – *extra cost
                      </label>
                      <p className="text-sm text-gray-600">
                        Advanced AI explanations and threat analysis with Gemini 2.5 Pro
                      </p>
                    </div>
                  </div>

                  {error && (
                    <div className="p-3 bg-red-50 border border-red-200 rounded text-red-700">
                      {error}
                    </div>
                  )}

                  <div className="flex justify-between mt-6">
                    <Button variant="outline" onClick={prevStep}>← Back</Button>
                    <Button onClick={nextStep} disabled={loading}>
                      {loading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
                      Next →
                    </Button>
                  </div>
                </CardContent>
              </Card>
            </motion.div>
          )}

          {/* Step 3: Content Authenticity */}
          {step === 3 && (
            <motion.div
              key="step3"
              initial={{ opacity: 0, x: 50 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -50 }}
              transition={{ duration: 0.3 }}
            >
              <Card className="max-w-xl mx-auto text-center">
                <CardHeader>
                  <CardTitle>Step 3 of 4: Content Authenticity</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="flex justify-center space-x-8">
                    <Button
                      variant={form.feedback === "real" ? "default" : "outline"}
                      onClick={() => setForm({ ...form, feedback: "real" })}
                      className="flex items-center space-x-2"
                    >
                      <ThumbsUp /> <span>Real / Safe</span>
                    </Button>
                    <Button
                      variant={form.feedback === "fake" ? "default" : "outline"}
                      onClick={() => setForm({ ...form, feedback: "fake" })}
                      className="flex items-center space-x-2"
                    >
                      <ThumbsDown /> <span>Fake / Suspicious</span>
                    </Button>
                  </div>

                  <div className="flex justify-between">
                    <Button variant="outline" onClick={prevStep}>← Back</Button>
                    <Button 
                      onClick={performScan} 
                      disabled={!form.feedback || loading}
                    >
                      {loading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
                      {loading ? "Scanning..." : "Start Scan 🔎"}
                    </Button>
                  </div>
                </CardContent>
              </Card>
            </motion.div>
          )}

          {/* Step 4: Results */}
          {step === 4 && (
            <motion.div
              key="step4"
              initial={{ opacity: 0, x: 50 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -50 }}
              transition={{ duration: 0.3 }}
            >
              <div className="max-w-4xl mx-auto">
                {/* Header */}
                <Card className="mb-6">
                  <CardHeader>
                    <CardTitle className="flex items-center justify-between">
                      <span>Step 4 of 4: Scan Results</span>
                      <Button variant="outline" onClick={() => { setStep(1); setScanResults(null); setError(""); }}>
                        🔄 New Scan
                      </Button>
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
                      <div>
                        <span className="font-medium">Target:</span>
                        <p className="text-gray-600">
                          {form.appType === "web" ? form.url : `${form.appName} (${form.appType})`}
                        </p>
                      </div>
                      <div>
                        <span className="font-medium">Scan Mode:</span>
                        <p className="text-gray-600">
                          {form.scanMode === "smart-shield" ? "Smart Shield (Quick)" : "Insight Shield (Deep)"}
                        </p>
                      </div>
                      <div>
                        <span className="font-medium">Pro Add-on:</span>
                        <p className="text-gray-600">
                          {form.proAddon ? "Enabled 🤖" : "Disabled"}
                        </p>
                      </div>
                    </div>
                  </CardContent>
                </Card>

                {/* Loading State */}
                {loading && (
                  <Card>
                    <CardContent className="text-center py-12">
                      <Loader2 className="h-8 w-8 animate-spin mx-auto mb-4" />
                      <h3 className="text-lg font-medium mb-2">Analyzing...</h3>
                      <p className="text-gray-600">
                        {form.scanMode === "smart-shield" 
                          ? "Running ultra-fast security checks..." 
                          : "Performing comprehensive analysis..."}
                      </p>
                    </CardContent>
                  </Card>
                )}

                {/* Error State */}
                {error && !loading && (
                  <Card>
                    <CardContent className="text-center py-12">
                      <div className="text-red-500 mb-4">
                        <span className="text-4xl">⚠️</span>
                      </div>
                      <h3 className="text-lg font-medium text-red-700 mb-2">Scan Failed</h3>
                      <p className="text-red-600 mb-4">{error}</p>
                      <div className="flex justify-center space-x-4">
                        <Button variant="outline" onClick={() => setStep(1)}>
                          ← Go Back
                        </Button>
                        <Button onClick={performScan}>
                          🔄 Try Again
                        </Button>
                      </div>
                    </CardContent>
                  </Card>
                )}

                {/* Results Display */}
                {scanResults && !loading && (
                  <div className="space-y-6">
                    <ResultsCard results={scanResults} />
                    
                    {/* Feedback Section */}
                    <Card>
                      <CardHeader>
                        <CardTitle>💬 Feedback</CardTitle>
                      </CardHeader>
                      <CardContent>
                        <p className="text-gray-600 mb-4">
                          Help us improve by rating this analysis:
                        </p>
                        <div className="flex space-x-4">
                          <Button variant="outline" className="flex items-center space-x-2">
                            <ThumbsUp className="h-4 w-4" />
                            <span>Accurate</span>
                          </Button>
                          <Button variant="outline" className="flex items-center space-x-2">
                            <ThumbsDown className="h-4 w-4" />
                            <span>Inaccurate</span>
                          </Button>
                        </div>
                      </CardContent>
                    </Card>
                  </div>
                )}
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}
