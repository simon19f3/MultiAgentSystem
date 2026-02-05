"use client";

import { useState } from "react";
import { generateBusinessPlan } from "@/lib/api";

export default function BusinessForm({
  onResult,
}: {
  onResult: (result: string) => void;
}) {
  const [businessIdea, setBusinessIdea] = useState("");
  const [targetMarket, setTargetMarket] = useState("");
  const [budget, setBudget] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await generateBusinessPlan({
        business_idea: businessIdea,
        target_market: targetMarket,
        budget,
      });

      onResult(response.result);
    } catch (err) {
      setError("Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="space-y-4 bg-white p-6 rounded-xl shadow"
    >
      <h2 className="text-xl font-semibold">Startup Details</h2>

      <input
        className="w-full border p-2 rounded"
        placeholder="Business idea"
        value={businessIdea}
        onChange={(e) => setBusinessIdea(e.target.value)}
        required
      />

      <input
        className="w-full border p-2 rounded"
        placeholder="Target market"
        value={targetMarket}
        onChange={(e) => setTargetMarket(e.target.value)}
        required
      />

      <input
        className="w-full border p-2 rounded"
        placeholder="Budget (e.g. $50,000)"
        value={budget}
        onChange={(e) => setBudget(e.target.value)}
        required
      />

      <button
        type="submit"
        disabled={loading}
        className="w-full bg-black text-white py-2 rounded hover:opacity-90"
      >
        {loading ? "Generating..." : "Generate Business Plan"}
      </button>

      {error && <p className="text-red-500 text-sm">{error}</p>}
    </form>
  );
}
