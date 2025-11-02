import { AlertTriangle, Zap, TrendingUp, Clock } from 'lucide-react';

export const StorytellingHero = ({ isVisible = false, onClose }) => {
  if (!isVisible) return null;

  return (
    <div className="fixed inset-0 bg-black/70 z-50 flex items-center justify-center p-4" onClick={onClose}>
      <div 
        className="bg-gradient-to-br from-gray-900 to-blue-900 text-white max-w-4xl w-full rounded-3xl shadow-2xl overflow-hidden animate-fade-in"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="p-8 pb-6">
          <h2 className="text-4xl font-bold mb-2">AgentVerse</h2>
          <p className="text-blue-200 text-lg">Multi-Agent AI Project Management</p>
        </div>

        {/* Content */}
        <div className="px-8 pb-8 space-y-8">
          {/* The Pain */}
          <div className="space-y-3">
            <div className="flex items-center gap-3">
              <AlertTriangle className="w-6 h-6 text-red-400" />
              <h3 className="text-xl font-bold text-red-400">The Pain Point</h3>
            </div>
            <p className="text-gray-300 text-lg pl-9">
              Teams waste <span className="text-white font-bold">1+ hour per developer per week</span> manually syncing Jira and Git. 
              Status meetings become a game of "Did anyone update the ticket?" 
              Managers have no real-time visibility into blockers, velocity, or team health.
            </p>
          </div>

          {/* Before → After */}
          <div className="grid md:grid-cols-2 gap-6">
            {/* Before */}
            <div className="bg-red-900/30 border border-red-500/50 rounded-2xl p-5">
              <h4 className="font-bold text-red-300 mb-3 flex items-center gap-2">
                <span className="text-2xl">😓</span> Before AgentVerse
              </h4>
              <ul className="space-y-2 text-gray-300 text-sm">
                <li>• Manual Jira updates after every commit</li>
                <li>• Stale tickets blocking deployments</li>
                <li>• 30-minute daily standups</li>
                <li>• Zero visibility into blockers</li>
                <li>• Reactive management (find out too late)</li>
              </ul>
            </div>

            {/* After */}
            <div className="bg-emerald-900/30 border border-emerald-500/50 rounded-2xl p-5">
              <h4 className="font-bold text-emerald-300 mb-3 flex items-center gap-2">
                <span className="text-2xl">✨</span> After AgentVerse
              </h4>
              <ul className="space-y-2 text-gray-300 text-sm">
                <li>• Auto-sync: commits → Jira updates</li>
                <li>• Real-time blocker detection</li>
                <li>• 5-minute check-ins (AI pre-summarizes)</li>
                <li>• Predictive ETA with ML regression</li>
                <li>• Proactive insights before issues escalate</li>
              </ul>
            </div>
          </div>

          {/* AI Agents in Action */}
          <div className="space-y-3">
            <div className="flex items-center gap-3">
              <Zap className="w-6 h-6 text-yellow-400" />
              <h3 className="text-xl font-bold text-yellow-400">AI Agents in Action</h3>
            </div>
            <div className="grid md:grid-cols-2 gap-4 pl-9">
              <div className="space-y-1">
                <div className="font-semibold text-blue-300">🔀 GitAgent</div>
                <p className="text-sm text-gray-400">Analyzes commits, extracts checklist items, tracks velocity</p>
              </div>
              <div className="space-y-1">
                <div className="font-semibold text-purple-300">📋 JiraAgent</div>
                <p className="text-sm text-gray-400">Detects blockers, monitors review queues, updates status</p>
              </div>
              <div className="space-y-1">
                <div className="font-semibold text-emerald-300">🧠 InsightAgent</div>
                <p className="text-sm text-gray-400">Forecasts trends, generates strategic recommendations</p>
              </div>
              <div className="space-y-1">
                <div className="font-semibold text-pink-300">💬 ChatAgent</div>
                <p className="text-sm text-gray-400">Answers questions, provides personalized insights</p>
              </div>
            </div>
          </div>

          {/* ROI */}
          <div className="space-y-3">
            <div className="flex items-center gap-3">
              <TrendingUp className="w-6 h-6 text-green-400" />
              <h3 className="text-xl font-bold text-green-400">Return on Investment</h3>
            </div>
            <div className="grid grid-cols-3 gap-4 pl-9">
              <div className="bg-blue-900/30 rounded-xl p-4 text-center border border-blue-500/30">
                <Clock className="w-6 h-6 text-blue-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">5+ hrs</div>
                <div className="text-xs text-gray-400 mt-1">saved per dev/week</div>
              </div>
              <div className="bg-purple-900/30 rounded-xl p-4 text-center border border-purple-500/30">
                <TrendingUp className="w-6 h-6 text-purple-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">25%</div>
                <div className="text-xs text-gray-400 mt-1">faster sprint velocity</div>
              </div>
              <div className="bg-emerald-900/30 rounded-xl p-4 text-center border border-emerald-500/30">
                <Zap className="w-6 h-6 text-emerald-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">100%</div>
                <div className="text-xs text-gray-400 mt-1">blocker visibility</div>
              </div>
            </div>
          </div>

          {/* CTA */}
          <div className="text-center pt-4">
            <button
              onClick={onClose}
              className="px-8 py-3 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 rounded-full font-bold text-lg transition-all transform hover:scale-105 shadow-lg"
            >
              Explore the Dashboard →
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
