/**
 * Task Card Component
 * Displays a task/ticket with status, progress, and actions
 * 
 * @param {string} jiraKey - Task identifier (e.g., "BRANCH-123")
 * @param {string} title - Task title
 * @param {string} status - Task status (To Do, In Progress, In Review, Done)
 * @param {number} percent - Completion percentage (0-100)
 * @param {string} priority - Priority level (High, Medium, Low)
 * @param {string} assignee - Assignee name
 * @param {object} lastCommit - Last commit info {sha, message}
 * @param {function} onViewTrace - Callback for viewing trace
 * @param {function} onApprove - Callback for approving (In Review only)
 */
import { Flame, User, CircleDot } from 'lucide-react';

export default function TaskCard({ 
  jiraKey, 
  title, 
  status, 
  percent = 0, 
  priority, 
  assignee,
  lastCommit,
  onViewTrace,
  onApprove 
}) {
  const priorityColors = {
    'High': 'text-red-600 dark:text-red-400',
    'Medium': 'text-yellow-600 dark:text-yellow-400',
    'Low': 'text-green-600 dark:text-green-400'
  };

  return (
    <div className="bg-gray-50 dark:bg-zinc-800 border border-gray-200 dark:border-zinc-700 rounded-2xl p-4 hover:shadow-md transition-shadow">
      {/* Header */}
      <div className="flex items-start justify-between mb-2">
        <div className="flex-1 min-w-0">
          <div className="font-mono text-xs text-blue-600 dark:text-blue-400 font-semibold">
            {jiraKey}
          </div>
          <div className="text-sm font-medium text-gray-900 dark:text-white mt-1 line-clamp-2">
            {title}
          </div>
        </div>
      </div>

      {/* Progress Bar */}
      <div className="space-y-2">
        <div className="w-full bg-gray-200 dark:bg-zinc-700 rounded-full h-2">
          <div
            className="bg-blue-600 h-2 rounded-full transition-all"
            style={{ width: `${Math.min(100, Math.max(0, percent))}%` }}
          />
        </div>
        <div className="text-xs text-gray-500 dark:text-gray-400">
          {percent}% complete
        </div>

        {/* Priority */}
        {priority && (
          <div className="flex items-center gap-2 text-xs">
            <Flame className={`w-3 h-3 ${priorityColors[priority]}`} />
            <span className={priorityColors[priority]}>{priority}</span>
          </div>
        )}

        {/* Assignee */}
        {assignee && (
          <div className="flex items-center gap-2 text-xs text-gray-500 dark:text-gray-400">
            <User className="w-3 h-3" />
            {assignee}
          </div>
        )}

        {/* Status */}
        <div className="flex items-center gap-2 text-xs text-gray-500 dark:text-gray-400">
          <CircleDot className="w-3 h-3" />
          {status}
        </div>

        {/* Last Commit */}
        {lastCommit && (
          <div className="text-xs text-gray-500 dark:text-gray-400 truncate">
            🌿 {lastCommit.message}
          </div>
        )}

        {/* Actions */}
        <div className="flex gap-2 pt-2">
          <button
            onClick={onViewTrace}
            className="flex-1 px-3 py-1.5 text-xs bg-gray-200 dark:bg-zinc-700 hover:bg-gray-300 dark:hover:bg-zinc-600 text-gray-900 dark:text-white rounded-lg transition-colors font-medium"
          >
            View Trace
          </button>
          {status === 'In Review' && onApprove && (
            <button
              onClick={onApprove}
              className="flex-1 px-3 py-1.5 text-xs bg-green-600 hover:bg-green-700 text-white rounded-lg transition-colors font-medium"
            >
              Approve
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
