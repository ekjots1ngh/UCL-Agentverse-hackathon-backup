/**
 * Kanban Column Component
 * Vertical column for organizing tasks by status
 * 
 * @param {string} title - Column title (e.g., "In Progress")
 * @param {Array} items - Array of task items
 * @param {React.ReactNode} children - Task cards to render
 */
export default function KanbanColumn({ title, count = 0, children }) {
  return (
    <div className="flex flex-col space-y-3 min-w-[280px]">
      {/* Column Header */}
      <div className="flex items-center justify-between px-1">
        <h3 className="font-semibold text-sm text-gray-900 dark:text-white">
          {title}
        </h3>
        <span className="text-xs bg-gray-200 dark:bg-zinc-700 text-gray-600 dark:text-zinc-400 px-2 py-1 rounded-full font-medium">
          {count}
        </span>
      </div>

      {/* Column Content */}
      <div className="space-y-2 min-h-[100px]">
        {children}
      </div>
    </div>
  );
}
