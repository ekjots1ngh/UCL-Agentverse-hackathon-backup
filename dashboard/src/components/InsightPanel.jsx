/**
 * Insight Panel Component
 * Displays AI-generated insights with gradient background
 * 
 * @param {Array} insights - Array of insight strings
 */
export default function InsightPanel({ insights = [] }) {
  if (!insights || insights.length === 0) return null;

  return (
    <div className="bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 border border-blue-200 dark:border-blue-800 rounded-xl p-4">
      <h3 className="text-sm font-semibold mb-3 text-gray-700 dark:text-zinc-300 flex items-center gap-2">
        <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
        Insights
      </h3>
      <ul className="space-y-1.5 text-sm text-gray-700 dark:text-zinc-300">
        {insights.map((insight, idx) => (
          <li key={idx} className="flex items-start gap-2">
            <span className="text-blue-600 dark:text-blue-400 mt-0.5">•</span>
            <span>{insight}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
