import React from "react";
import styles from "./App.module.css";

export default function App() {
  return (
    <div className={`${styles.container} min-h-screen flex items-center justify-center`}>
      <h1 className="text-3xl font-bold text-blue-600">
        Suspicious Link Scanner
      </h1>
    </div>
  );
}
