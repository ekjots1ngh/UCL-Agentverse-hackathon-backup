/**
 * Trace Drawer Component
 * Right slide-over panel for displaying task trace timeline
 * 
 * @param {boolean} open - Whether drawer is open
 * @param {function} onClose - Close handler
 * @param {string} jiraKey - Task identifier
 * @param {string} title - Task title
 * @param {Array} traces - Array of trace events [{step, detail, ts}]
 */
export default function TraceDrawer({ open, onClose, jiraKey, title, traces = [] }) {
  return (
    <>
      {/* Backdrop */}
      {open && (
        <div 
          className="fixed inset-0 bg-black/50 z-40 transition-opacity"
          onClick={onClose}
        />
      )}

      {/* Drawer */}
      <div
        className={`fixed right-0 top-0 h-full w-full max-w-md bg-white dark:bg-zinc-900 shadow-2xl z-50 overflow-y-auto transition-transform duration-300 ${
          open ? 'translate-x-0' : 'translate-x-full'
        }`}
      >
        {/* Header */}
        <div className="sticky top-0 bg-white dark:bg-zinc-900 border-b border-gray-200 dark:border-zinc-800 p-4 flex items-center justify-between">
          <div className="flex-1 min-w-0">
            <h2 className="text-lg font-bold text-gray-900 dark:text-white truncate">
              {jiraKey}
            </h2>
            <p className="text-sm text-gray-600 dark:text-zinc-400 truncate">
              {title}
            </p>
          </div>
          <button
            onClick={onClose}
            className="ml-4 p-2 hover:bg-gray-100 dark:hover:bg-zinc-800 rounded-lg transition-colors"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        {/* Timeline */}
        <div className="p-6">
          <h3 className="text-sm font-semibold mb-4 text-gray-700 dark:text-zinc-300">
            Timeline
          </h3>

          {traces.length > 0 ? (
            <div className="space-y-4">
              {traces.map((trace, idx) => (
                <div key={idx} className="flex gap-3">
                  {/* Timeline indicator */}
                  <div className="flex flex-col items-center">
                    <div className="w-2 h-2 bg-blue-600 rounded-full mt-1.5" />
                    {idx < traces.length - 1 && (
                      <div className="w-0.5 flex-1 bg-gray-300 dark:bg-zinc-700 mt-1" />
                    )}
                  </div>

                  {/* Content */}
                  <div className="flex-1 pb-4">
                    <div className="font-medium text-sm text-gray-900 dark:text-white">
                      {trace.step.replace(/_/g, ' ')}
                    </div>
                    <div className="text-xs text-gray-600 dark:text-zinc-400 mt-1">
                      {trace.detail}
                    </div>
                    <div className="text-xs text-gray-500 dark:text-zinc-500 mt-1">
                      {new Date(trace.ts).toLocaleString()}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8 text-sm text-gray-400 dark:text-zinc-500">
              No trace events yet
            </div>
          )}
        </div>
      </div>
    </>
  );
}
