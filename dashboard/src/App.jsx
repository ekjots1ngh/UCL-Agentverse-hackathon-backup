import { useState, useEffect } from 'react';
import { 
  Moon, 
  Sun, 
  Wifi, 
  WifiOff, 
  GitBranch, 
  TrendingUp, 
  Users, 
  Target,
  Send,
  X,
  CheckCircle,
  AlertCircle,
  Flame,
  User,
  CircleDot,
  Lightbulb
} from 'lucide-react';
import { LineChart, Line, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { LoadingSpinner, SkeletonCard, SkeletonKPI, SkeletonChart, SkeletonInsight } from './components/LoadingSpinner';
import { StorytellingHero } from './components/StorytellingHero';
import { MiniTimeline } from './components/MiniTimeline';
import { AgentNarration } from './components/AgentNarration';
import { ReadmeSummary } from './components/ReadmeSummary';
import { BurndownChart } from './components/BurndownChart';
import { LiveDemoTrigger } from './components/LiveDemoTrigger';

const API_BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000';

function App() {
  // Theme state - Auto-detect system theme
  const [darkMode, setDarkMode] = useState(() => {
    const saved = localStorage.getItem('darkMode');
    if (saved !== null) return JSON.parse(saved);
    
    // Auto-detect system theme
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  });
  
  const [showStory, setShowStory] = useState(false);
  
  // Live updates state
  const [liveUpdateToast, setLiveUpdateToast] = useState(null);

  // Data state
  const [tasks, setTasks] = useState([]);
  const [metrics, setMetrics] = useState(null);
  const [connected, setConnected] = useState(false);
  const [isLoadingData, setIsLoadingData] = useState(true);

  // UI state
  const [gitlabUrl, setGitlabUrl] = useState('');
  const [jqlQuery, setJqlQuery] = useState('project=ABC ORDER BY updated DESC');
  const [askQuestion, setAskQuestion] = useState('');
  const [askAnswer, setAskAnswer] = useState('');
  const [readmeSummary, setReadmeSummary] = useState(null);
  const [selectedTrace, setSelectedTrace] = useState(null);
  const [loading, setLoading] = useState({ ingest: false, sync: false, ask: false });

  // Toggle dark mode and listen to system theme changes
  useEffect(() => {
    document.documentElement.classList.toggle('dark', darkMode);
    localStorage.setItem('darkMode', JSON.stringify(darkMode));
  }, [darkMode]);
  
  // Listen for system theme changes
  useEffect(() => {
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
    const handleChange = (e) => {
      // Only auto-update if user hasn't manually set preference
      const saved = localStorage.getItem('darkMode');
      if (saved === null) {
        setDarkMode(e.matches);
      }
    };
    
    mediaQuery.addEventListener('change', handleChange);
    return () => mediaQuery.removeEventListener('change', handleChange);
  }, []);

  // Fetch data on mount
  useEffect(() => {
    const loadInitialData = async () => {
      setIsLoadingData(true);
      await fetchHealth();
      await Promise.all([fetchTasks(), fetchMetrics()]);
      setIsLoadingData(false);
    };
    
    loadInitialData();
    
    const interval = setInterval(() => {
      fetchTasks();
      fetchMetrics();
    }, 10000); // Refresh every 10s
    return () => clearInterval(interval);
  }, []);

  const fetchHealth = async () => {
    try {
      const res = await fetch(`${API_BASE}/health`);
      if (res.ok) setConnected(true);
    } catch {
      setConnected(false);
    }
  };

  const fetchTasks = async () => {
    try {
      const res = await fetch(`${API_BASE}/status/all`);
      if (res.ok) {
        const data = await res.json();
        setTasks(data);
      }
    } catch (err) {
      console.error('Failed to fetch tasks:', err);
    }
  };

  const fetchMetrics = async () => {
    try {
      const res = await fetch(`${API_BASE}/metrics`);
      if (res.ok) {
        const data = await res.json();
        setMetrics(data);
      }
    } catch (err) {
      console.error('Failed to fetch metrics:', err);
    }
  };

  const handleIngestRepo = async () => {
    if (!gitlabUrl.trim()) return;
    
    setLoading({ ...loading, ingest: true });
    try {
      // For demo, we'll just set the README summary from metrics
      // In production, you'd call an API to fetch the actual repo
      if (metrics?.readmeSummary) {
        setReadmeSummary(metrics.readmeSummary);
      }
    } finally {
      setLoading({ ...loading, ingest: false });
    }
  };

  const handleSyncJira = async () => {
    if (!jqlQuery.trim()) return;
    
    setLoading({ ...loading, sync: true });
    try {
      const res = await fetch(`${API_BASE}/jira/sync?jql=${encodeURIComponent(jqlQuery)}&max_results=50`, {
        method: 'POST'
      });
      if (res.ok) {
        await fetchTasks();
        await fetchMetrics();
      }
    } catch (err) {
      console.error('JIRA sync failed:', err);
    } finally {
      setLoading({ ...loading, sync: false });
    }
  };

  const handleAsk = async () => {
    if (!askQuestion.trim()) return;
    
    setLoading({ ...loading, ask: true });
    try {
      const res = await fetch(`${API_BASE}/ask`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ q: askQuestion })
      });
      if (res.ok) {
        const data = await res.json();
        setAskAnswer(data.answer);
      }
    } catch (err) {
      console.error('Ask failed:', err);
      setAskAnswer('Error: Could not reach agent');
    } finally {
      setLoading({ ...loading, ask: false });
    }
  };
  
  const handleLiveCommitTriggered = (data) => {
    // Refresh tasks and metrics when live commit is triggered
    fetchTasks();
    fetchMetrics();
    
    // Show animated toast
    setLiveUpdateToast({
      message: `${data.jiraKey} updated to ${data.percent}%`,
      timestamp: Date.now()
    });
    
    setTimeout(() => setLiveUpdateToast(null), 3000);
  };

  const handleApprove = async (jiraKey) => {
    try {
      const res = await fetch(`${API_BASE}/approve/merge/${jiraKey}`, {
        method: 'POST'
      });
      if (res.ok) {
        await fetchTasks();
        await fetchMetrics();
      }
    } catch (err) {
      console.error('Approve failed:', err);
    }
  };

  // Group tasks by status
  const groupedTasks = {
    'To Do': tasks.filter(t => t.status === 'To Do'),
    'In Progress': tasks.filter(t => t.status === 'In Progress'),
    'In Review': tasks.filter(t => t.status === 'In Review'),
    'Done': tasks.filter(t => t.status === 'Done')
  };

  const priorityColors = {
    'High': 'text-red-600 dark:text-red-400',
    'Medium': 'text-yellow-600 dark:text-yellow-400',
    'Low': 'text-green-600 dark:text-green-400'
  };

  // Pie chart data
  const pieData = Object.keys(groupedTasks).map(status => ({
    name: status,
    value: groupedTasks[status].length
  }));

  const COLORS = ['#9CA3AF', '#3B82F6', '#F59E0B', '#10B981'];

  return (
    <div className={`min-h-screen ${darkMode ? 'dark' : ''}`}>
      <div className="min-h-screen bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-gray-100 transition-colors">
        {/* Storytelling Hero Modal */}
        <StorytellingHero isVisible={showStory} onClose={() => setShowStory(false)} />
        
        {/* Header */}
        <header className="bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 sticky top-0 z-50">
          <div className="max-w-[1920px] mx-auto px-6 py-4 flex items-center justify-between">
            <div className="flex items-center gap-3">
              <GitBranch className="w-7 h-7 text-blue-600 dark:text-blue-400" />
              <h1 className="text-2xl font-bold">AgentVerse</h1>
              <span className="px-2 py-0.5 text-xs bg-gradient-to-r from-blue-500 to-purple-500 text-white rounded-full font-semibold">
                AI-Powered
              </span>
            </div>
            
            <div className="flex items-center gap-4">
              {/* Story button */}
              <button
                onClick={() => setShowStory(true)}
                className="flex items-center gap-2 px-3 py-1.5 bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white rounded-full text-sm font-medium transition-all transform hover:scale-105"
              >
                <Lightbulb className="w-4 h-4" />
                <span>Our Story</span>
              </button>
              
              {/* Connection badge */}
              <div className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-sm font-medium ${
                connected 
                  ? 'bg-green-100 dark:bg-green-900 text-green-700 dark:text-green-300' 
                  : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300'
              }`}>
                {connected ? <Wifi className="w-4 h-4" /> : <WifiOff className="w-4 h-4" />}
                <span>{connected ? 'Live' : 'Demo'}</span>
              </div>

              {/* Theme toggle */}
              <button
                onClick={() => setDarkMode(!darkMode)}
                className="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                aria-label="Toggle theme"
                title="Toggle theme (auto-detects system preference)"
              >
                {darkMode ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
              </button>
            </div>
          </div>
        </header>

        {/* Main content */}
        <main className="max-w-[1920px] mx-auto px-6 py-6 space-y-6">
          {/* Live Update Toast */}
          {liveUpdateToast && (
            <div className="fixed top-20 right-6 bg-gradient-to-r from-blue-500 to-purple-500 text-white px-6 py-3 rounded-xl shadow-lg z-50 animate-slide-up">
              <div className="flex items-center gap-2">
                <span className="text-lg">⚡</span>
                <div>
                  <div className="font-bold">Live Update!</div>
                  <div className="text-sm opacity-90">{liveUpdateToast.message}</div>
                </div>
              </div>
            </div>
          )}
          
          {/* Project Overview & Timeline Row */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <ReadmeSummary summary={readmeSummary} darkMode={darkMode} />
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <MiniTimeline tasks={tasks} darkMode={darkMode} />
              <AgentNarration darkMode={darkMode} />
            </div>
          </div>
          
          {/* Control Panels Row */}
          <div className="grid grid-cols-1 lg:grid-cols-4 gap-4">
            {/* Live Demo Trigger */}
            <LiveDemoTrigger 
              apiBase={API_BASE} 
              darkMode={darkMode}
              onCommitTriggered={handleLiveCommitTriggered}
            />
            
            {/* GitLab Input Panel */}
            <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
              <h3 className="text-sm font-semibold mb-3 text-gray-900 dark:text-white">GitLab Repository</h3>
              <div className="space-y-3">
                <input
                  type="text"
                  placeholder="https://gitlab.com/org/repo"
                  value={gitlabUrl}
                  onChange={(e) => setGitlabUrl(e.target.value)}
                  className="w-full px-3 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
                <button
                  onClick={handleIngestRepo}
                  disabled={loading.ingest}
                  className="w-full px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium text-sm disabled:opacity-50 transition-colors"
                >
                  {loading.ingest ? 'Ingesting...' : 'Ingest'}
                </button>
                
                {readmeSummary && (
                  <div className="mt-3 p-3 bg-gray-50 dark:bg-gray-700 rounded-lg text-xs space-y-2">
                    <p className="text-gray-600 dark:text-gray-400">{readmeSummary.description}</p>
                    <div className="text-gray-500 dark:text-gray-400">
                      <span className="font-semibold text-gray-900 dark:text-white">Tech:</span> {readmeSummary.techStack.join(', ')}
                    </div>
                    <div className="text-gray-500 dark:text-gray-400">
                      <span className="font-semibold text-gray-900 dark:text-white">Contributors:</span> {readmeSummary.contributors.join(', ')}
                    </div>
                  </div>
                )}
              </div>
            </div>

            {/* JIRA Sync Panel */}
            <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
              <h3 className="text-sm font-semibold mb-3 text-gray-900 dark:text-white">JIRA Sync</h3>
              <div className="space-y-3">
                <input
                  type="text"
                  placeholder="project=ABC ORDER BY updated DESC"
                  value={jqlQuery}
                  onChange={(e) => setJqlQuery(e.target.value)}
                  className="w-full px-3 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
                <button
                  onClick={handleSyncJira}
                  disabled={loading.sync}
                  className="w-full px-4 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg font-medium text-sm disabled:opacity-50 transition-colors"
                >
                  {loading.sync ? 'Syncing...' : 'Sync'}
                </button>
              </div>
            </div>

            {/* Ask Agent Panel */}
            <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
              <h3 className="text-sm font-semibold mb-3 text-gray-900 dark:text-white">Ask Agent</h3>
              <div className="space-y-3">
                <input
                  type="text"
                  placeholder="What's blocking the current sprint?"
                  value={askQuestion}
                  onChange={(e) => setAskQuestion(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleAsk()}
                  className="w-full px-3 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
                <button
                  onClick={handleAsk}
                  disabled={loading.ask}
                  className="w-full px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg font-medium text-sm disabled:opacity-50 transition-colors flex items-center justify-center gap-2"
                >
                  <Send className="w-4 h-4" />
                  {loading.ask ? 'Thinking...' : 'Ask'}
                </button>
                
                {askAnswer && (
                  <div className="mt-3 p-3 bg-emerald-50 dark:bg-emerald-900/20 rounded-lg text-xs text-gray-700 dark:text-gray-300 border border-emerald-200 dark:border-emerald-800">
                    {askAnswer}
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* KPI Strip */}
          {isLoadingData ? (
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <SkeletonKPI />
              <SkeletonKPI />
              <SkeletonKPI />
              <SkeletonKPI />
            </div>
          ) : metrics && (
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs font-medium text-gray-500 dark:text-gray-400">Tasks Done</span>
                  <Target className="w-4 h-4 text-blue-600 dark:text-blue-400" />
                </div>
                <div className="text-2xl font-bold text-gray-900 dark:text-white">
                  {metrics.kpis.tasksDone} <span className="text-sm text-gray-500 dark:text-gray-400">/ {metrics.kpis.tasksTotal}</span>
                </div>
              </div>

              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs font-medium text-gray-500 dark:text-gray-400">Avg Completion</span>
                  <CheckCircle className="w-4 h-4 text-green-600 dark:text-green-400" />
                </div>
                <div className="text-2xl font-bold text-gray-900 dark:text-white">{metrics.kpis.avgCompletionPct}%</div>
              </div>

              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs font-medium text-gray-500 dark:text-gray-400">Active Assignees</span>
                  <Users className="w-4 h-4 text-purple-600 dark:text-purple-400" />
                </div>
                <div className="text-2xl font-bold text-gray-900 dark:text-white">{metrics.kpis.activeAssignees}</div>
              </div>

              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs font-medium text-gray-500 dark:text-gray-400">Sprint Velocity</span>
                  <TrendingUp className="w-4 h-4 text-emerald-600 dark:text-emerald-400" />
                </div>
                <div className="text-2xl font-bold text-gray-900 dark:text-white">
                  {metrics.kpis.sprintVelocityPctChange > 0 ? '+' : ''}
                  {metrics.kpis.sprintVelocityPctChange}%
                </div>
              </div>
            </div>
          )}

          {/* Charts Row - 3 charts */}
          {isLoadingData ? (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
              <SkeletonChart />
              <SkeletonChart />
              <SkeletonChart />
            </div>
          ) : metrics && (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
              {/* Velocity Trend */}
              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
                <div className="flex items-center gap-2 mb-4">
                  <TrendingUp className="w-4 h-4 text-blue-600 dark:text-blue-400" />
                  <h3 className="text-sm font-semibold text-gray-900 dark:text-white">Velocity Trend</h3>
                </div>
                <ResponsiveContainer width="100%" height={200}>
                  <LineChart data={metrics.timeSeries.velocity}>
                    <CartesianGrid strokeDasharray="3 3" stroke={darkMode ? '#374151' : '#E5E7EB'} />
                    <XAxis dataKey="date" stroke={darkMode ? '#9CA3AF' : '#6B7280'} style={{ fontSize: '12px' }} />
                    <YAxis stroke={darkMode ? '#9CA3AF' : '#6B7280'} style={{ fontSize: '12px' }} />
                    <Tooltip 
                      contentStyle={{ 
                        backgroundColor: darkMode ? '#1F2937' : '#FFFFFF',
                        border: `1px solid ${darkMode ? '#374151' : '#E5E7EB'}`,
                        borderRadius: '6px'
                      }}
                    />
                    <Line type="monotone" dataKey="commits" stroke="#3B82F6" strokeWidth={2} dot={{ fill: '#3B82F6', r: 3 }} />
                  </LineChart>
                </ResponsiveContainer>
              </div>

              {/* Status Distribution */}
              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
                <div className="flex items-center gap-2 mb-4">
                  <Target className="w-4 h-4 text-purple-600 dark:text-purple-400" />
                  <h3 className="text-sm font-semibold text-gray-900 dark:text-white">Status Distribution</h3>
                </div>
                <ResponsiveContainer width="100%" height={200}>
                  <PieChart>
                    <Pie
                      data={pieData}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, value }) => value > 0 ? `${name}: ${value}` : ''}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {pieData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip 
                      contentStyle={{ 
                        backgroundColor: darkMode ? '#1F2937' : '#FFFFFF',
                        border: `1px solid ${darkMode ? '#374151' : '#E5E7EB'}`,
                        borderRadius: '6px'
                      }}
                    />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              
              {/* Burn-down Chart */}
              <BurndownChart tasks={tasks} darkMode={darkMode} />
            </div>
          )}

          {/* Insights */}
          {metrics?.insights && metrics.insights.length > 0 && (
            <div className="bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 rounded-2xl border border-blue-200 dark:border-blue-800 p-4 shadow-sm">
              <h3 className="text-sm font-semibold mb-3 text-gray-900 dark:text-white flex items-center gap-2">
                <AlertCircle className="w-4 h-4" />
                Insights
              </h3>
              <ul className="space-y-1 text-sm text-gray-700 dark:text-gray-300">
                {metrics.insights.map((insight, idx) => (
                  <li key={idx} className="flex items-start gap-2">
                    <span className="text-blue-600 dark:text-blue-400">•</span>
                    <span>{insight}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Kanban Board */}
          <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
            <h2 className="text-lg font-bold mb-4 text-gray-900 dark:text-white">Task Board</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {Object.keys(groupedTasks).map(status => (
                <div key={status} className="space-y-3">
                  <div className="flex items-center justify-between">
                    <h3 className="font-semibold text-sm text-gray-900 dark:text-white">{status}</h3>
                    <span className="text-xs bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 px-2 py-1 rounded-full">
                      {groupedTasks[status].length}
                    </span>
                  </div>
                  
                  <div className="space-y-2">
                    {groupedTasks[status].length === 0 ? (
                      <div className="text-center py-8 text-sm text-gray-400 dark:text-gray-500">
                        No items
                      </div>
                    ) : (
                      groupedTasks[status].map(task => (
                        <div
                          key={task.jiraKey}
                          className="bg-gray-50 dark:bg-gray-700 border border-gray-200 dark:border-gray-600 rounded-2xl p-4 hover:shadow-md transition-shadow cursor-pointer"
                        >
                          <div className="flex items-start justify-between mb-2">
                            <div className="flex-1 min-w-0">
                              <div className="font-mono text-xs text-blue-600 dark:text-blue-400 font-semibold">
                                {task.jiraKey}
                              </div>
                              <div className="text-sm font-medium mt-1 text-gray-900 dark:text-white">{task.title}</div>
                            </div>
                          </div>

                          <div className="space-y-2">
                            {/* Progress bar */}
                            <div className="w-full bg-gray-200 dark:bg-gray-600 rounded-full h-2">
                              <div
                                className="bg-blue-600 h-2 rounded-full transition-all"
                                style={{ width: `${task.percent}%` }}
                              />
                            </div>
                            <div className="text-xs text-gray-500 dark:text-gray-400">
                              {task.percent}% complete
                            </div>

                            {/* Priority */}
                            {task.priority && (
                              <div className="flex items-center gap-2 text-xs">
                                <Flame className={`w-3 h-3 ${priorityColors[task.priority]}`} />
                                <span className={priorityColors[task.priority]}>{task.priority}</span>
                              </div>
                            )}

                            {/* Assignee */}
                            {task.assignee && (
                              <div className="flex items-center gap-2 text-xs text-gray-500 dark:text-gray-400">
                                <User className="w-3 h-3" />
                                {task.assignee}
                              </div>
                            )}

                            {/* Status indicator */}
                            <div className="flex items-center gap-2 text-xs text-gray-500 dark:text-gray-400">
                              <CircleDot className="w-3 h-3" />
                              {task.status}
                            </div>

                            {/* Last commit */}
                            {task.lastCommit && (
                              <div className="text-xs text-gray-500 dark:text-gray-400 truncate">
                                <GitBranch className="w-3 h-3 inline mr-1" />
                                {task.lastCommit.message}
                              </div>
                            )}

                            {/* Buttons */}
                            <div className="flex gap-2 pt-2">
                              <button
                                onClick={() => setSelectedTrace(task)}
                                className="flex-1 px-3 py-1.5 text-xs bg-gray-200 dark:bg-gray-600 hover:bg-gray-300 dark:hover:bg-gray-500 text-gray-900 dark:text-white rounded-lg transition-colors font-medium"
                              >
                                View Trace
                              </button>
                              {task.status === 'In Review' && (
                                <button
                                  onClick={() => handleApprove(task.jiraKey)}
                                  className="flex-1 px-3 py-1.5 text-xs bg-green-600 hover:bg-green-700 text-white rounded-lg transition-colors font-medium"
                                >
                                  Approve
                                </button>
                              )}
                            </div>
                          </div>
                        </div>
                      ))
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </main>

        {/* Trace Drawer */}
        {selectedTrace && (
          <div className="fixed inset-0 bg-black/50 z-50 flex items-center justify-end" onClick={() => setSelectedTrace(null)}>
            <div 
              className="bg-white dark:bg-gray-800 w-full max-w-md h-full shadow-2xl overflow-y-auto"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="sticky top-0 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 p-4 flex items-center justify-between">
                <div>
                  <h2 className="text-lg font-bold">{selectedTrace.jiraKey}</h2>
                  <p className="text-sm text-gray-600 dark:text-gray-400">{selectedTrace.title}</p>
                </div>
                <button
                  onClick={() => setSelectedTrace(null)}
                  className="p-2 hover:bg-gray-100 dark:hover:bg-gray-700 rounded transition-colors"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>

              <div className="p-6">
                <h3 className="text-sm font-semibold mb-4 text-gray-700 dark:text-gray-300">Timeline</h3>
                
                {selectedTrace.traces.length > 0 ? (
                  <div className="space-y-4">
                    {selectedTrace.traces.map((trace, idx) => (
                      <div key={idx} className="flex gap-3">
                        <div className="flex flex-col items-center">
                          <div className="w-2 h-2 bg-blue-600 rounded-full mt-1.5" />
                          {idx < selectedTrace.traces.length - 1 && (
                            <div className="w-0.5 h-full bg-gray-300 dark:bg-gray-600 mt-1" />
                          )}
                        </div>
                        <div className="flex-1 pb-4">
                          <div className="font-medium text-sm">{trace.step.replace(/_/g, ' ')}</div>
                          <div className="text-xs text-gray-600 dark:text-gray-400 mt-1">{trace.detail}</div>
                          <div className="text-xs text-gray-500 dark:text-gray-500 mt-1">
                            {new Date(trace.ts).toLocaleString()}
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="text-center py-8 text-sm text-gray-400">
                    No trace events yet
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
