import { useState, useEffect } from 'react';
import { Zap, Radio, Circle } from 'lucide-react';

export const LiveDemoTrigger = ({ apiBase, darkMode, onCommitTriggered }) => {
  const [isConnected, setIsConnected] = useState(false);
  const [isTriggering, setIsTriggering] = useState(false);
  const [lastEvent, setLastEvent] = useState(null);
  const [eventCount, setEventCount] = useState(0);

  // Connect to SSE stream
  useEffect(() => {
    const eventSource = new EventSource(`${apiBase}/events/stream`);
    
    eventSource.addEventListener('connected', () => {
      setIsConnected(true);
      console.log('📡 Connected to live event stream');
    });
    
    eventSource.addEventListener('task_updated', (e) => {
      const data = JSON.parse(e.data);
      setLastEvent({ type: 'task_updated', data });
      setEventCount(prev => prev + 1);
      if (onCommitTriggered) onCommitTriggered(data);
    });
    
    eventSource.addEventListener('agent_action', (e) => {
      const data = JSON.parse(e.data);
      setLastEvent({ type: 'agent_action', data });
      setEventCount(prev => prev + 1);
    });
    
    eventSource.addEventListener('insight_generated', (e) => {
      const data = JSON.parse(e.data);
      setLastEvent({ type: 'insight_generated', data });
      setEventCount(prev => prev + 1);
    });
    
    eventSource.addEventListener('metrics_changed', (e) => {
      const data = JSON.parse(e.data);
      setLastEvent({ type: 'metrics_changed', data });
      setEventCount(prev => prev + 1);
    });
    
    eventSource.onerror = () => {
      setIsConnected(false);
      console.error('❌ SSE connection lost');
    };
    
    return () => {
      eventSource.close();
      setIsConnected(false);
    };
  }, [apiBase, onCommitTriggered]);

  const handleTriggerCommit = async () => {
    setIsTriggering(true);
    try {
      const response = await fetch(`${apiBase}/demo/trigger-commit`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
      });
      
      if (response.ok) {
        const result = await response.json();
        console.log('🎬 Demo commit triggered:', result);
        
        // Show success toast
        const toast = document.createElement('div');
        toast.className = 'fixed top-20 right-6 bg-gradient-to-r from-green-500 to-emerald-500 text-white px-6 py-3 rounded-xl shadow-lg z-50 animate-slide-up';
        toast.innerHTML = `
          <div class="flex items-center gap-2">
            <span class="text-lg">✨</span>
            <div>
              <div class="font-bold">Live Commit Triggered!</div>
              <div class="text-sm opacity-90">${result.task.commit}</div>
            </div>
          </div>
        `;
        document.body.appendChild(toast);
        setTimeout(() => toast.remove(), 4000);
      }
    } catch (error) {
      console.error('Failed to trigger demo commit:', error);
    } finally {
      setIsTriggering(false);
    }
  };

  return (
    <div className="bg-gradient-to-br from-purple-50 to-pink-50 dark:from-purple-950/30 dark:to-pink-950/30 rounded-2xl border border-purple-200 dark:border-purple-800 p-4 shadow-sm">
      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center gap-2">
          <Radio className="w-4 h-4 text-purple-600 dark:text-purple-400" />
          <h3 className="text-sm font-semibold text-gray-900 dark:text-white">Live Demo Controls</h3>
        </div>
        <div className="flex items-center gap-1.5">
          <Circle 
            className={`w-2 h-2 ${isConnected ? 'fill-green-500 text-green-500 animate-pulse' : 'fill-gray-400 text-gray-400'}`} 
          />
          <span className="text-xs text-gray-500 dark:text-gray-400">
            {isConnected ? 'Live' : 'Offline'}
          </span>
        </div>
      </div>

      {/* Trigger Button */}
      <button
        onClick={handleTriggerCommit}
        disabled={isTriggering || !isConnected}
        className="w-full px-4 py-3 bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 disabled:from-gray-400 disabled:to-gray-500 text-white rounded-xl font-semibold text-sm transition-all transform hover:scale-105 disabled:scale-100 shadow-lg flex items-center justify-center gap-2"
      >
        <Zap className={`w-4 h-4 ${isTriggering ? 'animate-pulse' : ''}`} />
        {isTriggering ? 'Triggering...' : '🎬 Trigger Live Commit'}
      </button>

      {/* Demo Instructions */}
      <div className="mt-3 p-3 bg-white dark:bg-gray-800 rounded-lg text-xs space-y-2">
        <div className="font-semibold text-gray-700 dark:text-gray-300">
          🎯 For Judge Demo:
        </div>
        <ol className="list-decimal list-inside space-y-1 text-gray-600 dark:text-gray-400">
          <li>Click trigger button</li>
          <li>Watch task cards update live</li>
          <li>See agents narrate actions</li>
          <li>Observe KPIs change instantly</li>
        </ol>
      </div>

      {/* Last Event Preview */}
      {lastEvent && (
        <div className="mt-3 p-2 bg-purple-100 dark:bg-purple-900/30 rounded-lg">
          <div className="text-xs font-semibold text-purple-700 dark:text-purple-300 mb-1">
            Latest Event ({eventCount} total)
          </div>
          <div className="text-xs text-purple-600 dark:text-purple-400 font-mono">
            {lastEvent.type}
          </div>
          <div className="text-xs text-gray-600 dark:text-gray-400 mt-1 truncate">
            {JSON.stringify(lastEvent.data).slice(0, 60)}...
          </div>
        </div>
      )}
    </div>
  );
};
