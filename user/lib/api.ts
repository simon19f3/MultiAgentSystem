export type BusinessPlanRequest = {
  business_idea: string;
  target_market: string;
  budget: string;
};

export async function generateBusinessPlan(
  data: BusinessPlanRequest
) {
  const res = await fetch("http://localhost:8000/api/generate-plan", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (!res.ok) {
    throw new Error("Failed to generate business plan");
  }

  return res.json();
}
