import { GitCommit, AlertCircle, CheckCircle2, Clock } from 'lucide-react';

export const MiniTimeline = ({ tasks, darkMode }) => {
  // Aggregate this week's activity
  const getWeekActivity = () => {
    const now = new Date();
    const weekAgo = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000);
    
    const events = [];
    
    tasks.forEach(task => {
      // Add commits from this week
      if (task.lastCommit) {
        const commitDate = new Date(task.lastCommit.timestamp || now);
        if (commitDate >= weekAgo) {
          events.push({
            type: 'commit',
            timestamp: commitDate,
            message: task.lastCommit.message,
            task: task.jiraKey,
            author: task.assignee || 'Unknown'
          });
        }
      }
      
      // Add status changes (simulated from traces)
      if (task.traces && task.traces.length > 0) {
        task.traces.forEach(trace => {
          const traceDate = new Date(trace.ts);
          if (traceDate >= weekAgo && trace.step.includes('status')) {
            events.push({
              type: 'status',
              timestamp: traceDate,
              message: trace.detail,
              task: task.jiraKey,
              author: task.assignee || 'System'
            });
          }
        });
      }
    });
    
    // Sort by timestamp (newest first)
    return events.sort((a, b) => b.timestamp - a.timestamp).slice(0, 8);
  };

  const weekActivity = getWeekActivity();
  
  const getEventIcon = (type) => {
    switch(type) {
      case 'commit':
        return <GitCommit className="w-3.5 h-3.5 text-blue-500" />;
      case 'status':
        return <CheckCircle2 className="w-3.5 h-3.5 text-green-500" />;
      default:
        return <AlertCircle className="w-3.5 h-3.5 text-gray-500" />;
    }
  };
  
  const formatTime = (date) => {
    const now = new Date();
    const diff = now - date;
    const minutes = Math.floor(diff / 60000);
    const hours = Math.floor(diff / 3600000);
    const days = Math.floor(diff / 86400000);
    
    if (minutes < 60) return `${minutes}m ago`;
    if (hours < 24) return `${hours}h ago`;
    return `${days}d ago`;
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
      <div className="flex items-center gap-2 mb-3">
        <Clock className="w-4 h-4 text-purple-600 dark:text-purple-400" />
        <h3 className="text-sm font-semibold text-gray-900 dark:text-white">This Week's Activity</h3>
      </div>
      
      {weekActivity.length === 0 ? (
        <div className="text-center py-6 text-sm text-gray-400 dark:text-gray-500">
          No recent activity
        </div>
      ) : (
        <div className="space-y-2 max-h-64 overflow-y-auto">
          {weekActivity.map((event, idx) => (
            <div 
              key={idx}
              className="flex gap-3 p-2 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-700/50 transition-colors"
            >
              <div className="flex-shrink-0 mt-0.5">
                {getEventIcon(event.type)}
              </div>
              <div className="flex-1 min-w-0">
                <div className="flex items-start justify-between gap-2">
                  <div className="flex-1 min-w-0">
                    <p className="text-xs text-gray-900 dark:text-gray-100 font-medium truncate">
                      {event.message}
                    </p>
                    <div className="flex items-center gap-2 mt-1">
                      <span className="text-xs font-mono text-blue-600 dark:text-blue-400">
                        {event.task}
                      </span>
                      <span className="text-xs text-gray-500 dark:text-gray-400">
                        by {event.author}
                      </span>
                    </div>
                  </div>
                  <span className="text-xs text-gray-400 dark:text-gray-500 whitespace-nowrap">
                    {formatTime(event.timestamp)}
                  </span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
      
      {/* Summary footer */}
      {weekActivity.length > 0 && (
        <div className="mt-3 pt-3 border-t border-gray-200 dark:border-gray-600 flex items-center justify-between text-xs">
          <span className="text-gray-500 dark:text-gray-400">
            {weekActivity.filter(e => e.type === 'commit').length} commits
          </span>
          <span className="text-gray-500 dark:text-gray-400">
            {weekActivity.filter(e => e.type === 'status').length} updates
          </span>
          <span className="text-gray-500 dark:text-gray-400">
            Last 7 days
          </span>
        </div>
      )}
    </div>
  );
};
