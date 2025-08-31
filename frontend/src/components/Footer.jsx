import React from "react";

export default function Footer() {
  return (
    <footer className="mt-8 border-t bg-white">
      <div className="max-w-6xl mx-auto px-6 py-6 flex justify-between items-center text-sm text-gray-600">
        <div>Powered by AI • Open Threat Intel</div>
        <div className="flex gap-4">
          <a className="hover:underline" href="#">Privacy</a>
          <a className="hover:underline" href="#">Terms</a>
          <a className="hover:underline" href="#">About</a>
        </div>
      </div>
    </footer>
  );
}
