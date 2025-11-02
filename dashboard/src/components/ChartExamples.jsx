/**
 * Chart Components Examples
 * 
 * Demonstrates usage of VelocityChart and StatusPieChart components
 */

import { VelocityChart, StatusPieChart } from './components';

// ============================================
// Example 1: Velocity Chart
// ============================================

// Sample velocity data
const velocityData = [
  { date: "2025-10-20", commits: 6 },
  { date: "2025-10-27", commits: 8 },
  { date: "2025-11-03", commits: 9 }
];

function VelocityExample() {
  return (
    <div className="p-6">
      <VelocityChart data={velocityData} />
    </div>
  );
}

// ============================================
// Example 2: Status Pie Chart
// ============================================

// Sample status distribution data
const statusData = [
  { name: "To Do", value: 3 },
  { name: "In Progress", value: 5 },
  { name: "In Review", value: 2 },
  { name: "Done", value: 12 }
];

function StatusExample() {
  return (
    <div className="p-6">
      <StatusPieChart data={statusData} />
    </div>
  );
}

// ============================================
// Example 3: Side-by-Side Charts
// ============================================

function ChartsDashboard() {
  return (
    <div className="p-6 space-y-6">
      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <VelocityChart data={velocityData} />
        <StatusPieChart data={statusData} />
      </div>
    </div>
  );
}

// ============================================
// Example 4: With Dynamic Data from API
// ============================================

import { useState, useEffect } from 'react';

function LiveCharts() {
  const [metrics, setMetrics] = useState(null);

  useEffect(() => {
    async function fetchMetrics() {
      const res = await fetch('http://127.0.0.1:8000/metrics');
      const data = await res.json();
      setMetrics(data);
    }
    fetchMetrics();
  }, []);

  if (!metrics) return <div>Loading...</div>;

  // Convert tasks to status distribution
  const statusData = [
    { name: "To Do", value: metrics.kpis.tasksTotal - metrics.kpis.tasksDone },
    { name: "Done", value: metrics.kpis.tasksDone }
  ];

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <VelocityChart data={metrics.timeSeries.velocity} />
      <StatusPieChart data={statusData} />
    </div>
  );
}

// ============================================
// Example 5: Custom Styling
// ============================================

function CustomStyledCharts() {
  return (
    <div className="p-6 space-y-6 bg-gray-50 dark:bg-zinc-950">
      {/* With custom wrapper */}
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl font-bold mb-4 dark:text-white">
          Project Metrics
        </h2>
        
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <VelocityChart data={velocityData} />
          <StatusPieChart data={statusData} />
        </div>
      </div>
    </div>
  );
}

// ============================================
// Example 6: Responsive Layout
// ============================================

function ResponsiveCharts() {
  return (
    <div className="container mx-auto p-4">
      {/* Mobile: Stacked, Desktop: Side-by-side */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <VelocityChart data={velocityData} />
        <StatusPieChart data={statusData} />
      </div>
    </div>
  );
}

// ============================================
// Data Format Requirements
// ============================================

/*

VelocityChart expects:
[
  { date: string, commits: number },
  ...
]

StatusPieChart expects:
[
  { name: string, value: number },
  ...
]

Both support:
- Automatic dark mode detection
- Manual dark mode via darkMode prop
- Empty data arrays (shows empty chart)
- Responsive sizing via ResponsiveContainer

*/

// ============================================
// API Integration Example
// ============================================

async function fetchAndDisplayCharts() {
  // Fetch from /metrics endpoint
  const response = await fetch('http://127.0.0.1:8000/metrics');
  const data = await response.json();

  // data.timeSeries.velocity is ready for VelocityChart
  // data should be transformed for StatusPieChart

  return {
    velocity: data.timeSeries.velocity,
    status: [
      { name: "To Do", value: 3 },
      { name: "In Progress", value: 5 },
      { name: "In Review", value: 2 },
      { name: "Done", value: 12 }
    ]
  };
}

export {
  VelocityExample,
  StatusExample,
  ChartsDashboard,
  LiveCharts,
  CustomStyledCharts,
  ResponsiveCharts
};
