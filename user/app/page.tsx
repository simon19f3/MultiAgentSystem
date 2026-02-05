"use client";

import { useState } from "react";
import BusinessForm from "@/components/BusinessForm";
import ResultViewer from "@/components/ResultViewer";

export default function HomePage() {
  const [result, setResult] = useState("");

  return (
    <main className="min-h-screen bg-gray-100 p-6">
      <div className="max-w-3xl mx-auto space-y-6">
        <h1 className="text-3xl font-bold text-center">
          AI Startup Business Plan Generator
        </h1>

        <BusinessForm onResult={setResult} />
        <ResultViewer result={result} />
      </div>
    </main>
  );
}
