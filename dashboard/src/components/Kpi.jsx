/**
 * KPI Card Component
 * Displays a key metric with optional hint text
 * 
 * @param {string} label - The metric label (e.g., "Tasks Done")
 * @param {string|number} value - The metric value (e.g., "12 / 27")
 * @param {string} hint - Optional hint/description text
 * @param {React.ReactNode} icon - Optional icon component
 */
export default function Kpi({ label, value, hint, icon }) {
  return (
    <div className="bg-white dark:bg-zinc-900 border border-gray-200 dark:border-zinc-800 rounded-2xl p-4">
      <div className="flex items-center justify-between mb-2">
        <div className="text-xs font-medium text-gray-500 dark:text-zinc-400">{label}</div>
        {icon && <div className="text-gray-400 dark:text-zinc-500">{icon}</div>}
      </div>
      <div className="text-2xl font-semibold text-gray-900 dark:text-white">{value}</div>
      {hint && <div className="text-xs text-gray-400 dark:text-zinc-500 mt-1">{hint}</div>}
    </div>
  );
}
