/**
 * Chart Container Component
 * Wrapper for chart visualizations with title and dark mode support
 * 
 * @param {string} title - Chart title
 * @param {React.ReactNode} children - Chart component (Recharts)
 */
export default function ChartContainer({ title, children }) {
  return (
    <div className="bg-white dark:bg-zinc-900 border border-gray-200 dark:border-zinc-800 rounded-xl p-4">
      <h3 className="text-sm font-semibold mb-4 text-gray-700 dark:text-zinc-300">
        {title}
      </h3>
      <div className="w-full">
        {children}
      </div>
    </div>
  );
}
