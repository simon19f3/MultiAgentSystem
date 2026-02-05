export default function ResultViewer({ result }: { result: string }) {
  if (!result) return null;

  return (
    <div className="mt-6 bg-gray-50 p-6 rounded-xl shadow">
      <h2 className="text-xl font-semibold mb-4">
        Generated Business Plan
      </h2>

      <pre className="whitespace-pre-wrap text-sm">
        {result}
      </pre>
    </div>
  );
}
