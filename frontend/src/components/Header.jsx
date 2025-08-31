import React from "react";

export default function Header() {
  return (
    <header className="header-gradient text-white py-10 rounded-b-2xl shadow-sm">
      <div className="max-w-6xl mx-auto px-6 text-center">
        <h1 className="text-4xl font-extrabold tracking-tight">Suspicious Link Scanner</h1>
        <p className="mt-2 text-lg opacity-90">Protect yourself from phishing and malicious links</p>
      </div>
    </header>
  );
}
