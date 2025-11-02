import { useState, useEffect } from 'react';
import { Sparkles, Activity } from 'lucide-react';

export const AgentNarration = ({ darkMode }) => {
  const [currentNarration, setCurrentNarration] = useState(null);
  const [narrationHistory, setNarrationHistory] = useState([]);

  // Simulate agent narrations (in production, this would come from SSE)
  const demoNarrations = [
    {
      agent: '🔀 GitAgent',
      action: 'Analyzed commit abc123',
      detail: 'Found 3 checklist items completed. Velocity increased by 8%.',
      color: 'blue',
      timestamp: new Date()
    },
    {
      agent: '📋 JiraAgent',
      action: 'Updated AGV-102 to 85%',
      detail: 'Task nearing completion. No blockers detected.',
      color: 'purple',
      timestamp: new Date()
    },
    {
      agent: '🧠 InsightAgent',
      action: 'Generated weekly summary',
      detail: 'Sprint velocity up 12%. Recommend prioritizing code reviews.',
      color: 'emerald',
      timestamp: new Date()
    },
    {
      agent: '💬 ChatAgent',
      action: 'Answered user question',
      detail: '"What\'s blocking Bob?" → No current blockers. Last task 92% done.',
      color: 'pink',
      timestamp: new Date()
    }
  ];

  useEffect(() => {
    // Cycle through demo narrations
    let index = 0;
    const interval = setInterval(() => {
      const narration = {
        ...demoNarrations[index % demoNarrations.length],
        timestamp: new Date()
      };
      setCurrentNarration(narration);
      setNarrationHistory(prev => [narration, ...prev].slice(0, 5));
      index++;
    }, 5000);

    // Set initial narration
    setCurrentNarration(demoNarrations[0]);
    setNarrationHistory([demoNarrations[0]]);

    return () => clearInterval(interval);
  }, []);

  const colorClasses = {
    blue: 'from-blue-500/20 to-blue-600/20 border-blue-500/50',
    purple: 'from-purple-500/20 to-purple-600/20 border-purple-500/50',
    emerald: 'from-emerald-500/20 to-emerald-600/20 border-emerald-500/50',
    pink: 'from-pink-500/20 to-pink-600/20 border-pink-500/50'
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
      <div className="flex items-center gap-2 mb-3">
        <Activity className="w-4 h-4 text-blue-600 dark:text-blue-400" />
        <h3 className="text-sm font-semibold text-gray-900 dark:text-white">Agent Activity Live</h3>
        <div className="ml-auto flex items-center gap-1.5">
          <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
          <span className="text-xs text-gray-500 dark:text-gray-400">Live</span>
        </div>
      </div>

      {/* Current Narration (Highlighted) */}
      {currentNarration && (
        <div className={`bg-gradient-to-r ${colorClasses[currentNarration.color]} border rounded-xl p-4 mb-3 animate-slide-up`}>
          <div className="flex items-start gap-3">
            <Sparkles className="w-5 h-5 text-yellow-500 flex-shrink-0 mt-0.5" />
            <div className="flex-1">
              <div className="font-semibold text-sm text-gray-900 dark:text-white mb-1">
                {currentNarration.agent}
              </div>
              <div className="text-xs text-gray-700 dark:text-gray-300 font-medium mb-1">
                {currentNarration.action}
              </div>
              <div className="text-xs text-gray-600 dark:text-gray-400">
                {currentNarration.detail}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Recent History */}
      <div className="space-y-2">
        <h4 className="text-xs font-medium text-gray-500 dark:text-gray-400">Recent Actions</h4>
        {narrationHistory.slice(1).map((narration, idx) => (
          <div 
            key={idx}
            className="flex items-start gap-2 p-2 rounded-lg bg-gray-50 dark:bg-gray-700/50 text-xs"
          >
            <span className="flex-shrink-0">{narration.agent.split(' ')[0]}</span>
            <div className="flex-1 min-w-0">
              <div className="text-gray-700 dark:text-gray-300 truncate">
                {narration.action}
              </div>
            </div>
            <span className="text-gray-400 dark:text-gray-500 text-xs whitespace-nowrap">
              {Math.floor((new Date() - narration.timestamp) / 1000)}s ago
            </span>
          </div>
        ))}
      </div>

      {/* Agent Status Summary */}
      <div className="mt-4 pt-3 border-t border-gray-200 dark:border-gray-600 grid grid-cols-4 gap-2 text-center">
        <div>
          <div className="text-xs text-gray-500 dark:text-gray-400">🔀</div>
          <div className="text-xs font-medium text-gray-900 dark:text-white mt-0.5">Git</div>
        </div>
        <div>
          <div className="text-xs text-gray-500 dark:text-gray-400">📋</div>
          <div className="text-xs font-medium text-gray-900 dark:text-white mt-0.5">Jira</div>
        </div>
        <div>
          <div className="text-xs text-gray-500 dark:text-gray-400">🧠</div>
          <div className="text-xs font-medium text-gray-900 dark:text-white mt-0.5">Insight</div>
        </div>
        <div>
          <div className="text-xs text-gray-500 dark:text-gray-400">💬</div>
          <div className="text-xs font-medium text-gray-900 dark:text-white mt-0.5">Chat</div>
        </div>
      </div>
    </div>
  );
};
