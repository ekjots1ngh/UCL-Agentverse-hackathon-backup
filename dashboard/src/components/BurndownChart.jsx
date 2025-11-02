import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts';
import { TrendingDown } from 'lucide-react';

export const BurndownChart = ({ tasks, darkMode }) => {
  // Calculate burn-down data
  const generateBurndownData = () => {
    // Simulate sprint duration (14 days)
    const sprintDays = 14;
    const today = new Date();
    const sprintStart = new Date(today.getTime() - 10 * 24 * 60 * 60 * 1000); // 10 days ago
    
    // Calculate total story points (use task count as proxy)
    const totalPoints = tasks.length * 10; // Assume 10 points per task
    
    // Calculate ideal burn rate
    const idealBurnRate = totalPoints / sprintDays;
    
    // Generate data points
    const data = [];
    for (let day = 0; day <= sprintDays; day++) {
      const date = new Date(sprintStart.getTime() + day * 24 * 60 * 60 * 1000);
      const dateStr = `Day ${day}`;
      
      // Ideal line (linear)
      const ideal = totalPoints - (idealBurnRate * day);
      
      // Actual line (based on task completion)
      let actual;
      if (day === 0) {
        actual = totalPoints;
      } else if (day <= 10) {
        // Calculate based on completed tasks
        const completionRate = tasks.reduce((sum, t) => sum + t.percent, 0) / tasks.length / 100;
        const completed = totalPoints * completionRate * (day / 10);
        actual = totalPoints - completed;
      } else {
        // Projected (use current velocity)
        const completionRate = tasks.reduce((sum, t) => sum + t.percent, 0) / tasks.length / 100;
        const completed = totalPoints * completionRate * (day / 10);
        actual = totalPoints - completed;
      }
      
      data.push({
        day: dateStr,
        ideal: Math.max(0, Math.round(ideal)),
        actual: Math.max(0, Math.round(actual)),
        isProjected: day > 10
      });
    }
    
    return data;
  };

  const burndownData = generateBurndownData();
  const currentDay = 10;

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
      <div className="flex items-center gap-2 mb-4">
        <TrendingDown className="w-4 h-4 text-orange-600 dark:text-orange-400" />
        <h3 className="text-sm font-semibold text-gray-900 dark:text-white">Sprint Burn-down</h3>
      </div>
      
      <ResponsiveContainer width="100%" height={200}>
        <LineChart data={burndownData}>
          <CartesianGrid strokeDasharray="3 3" stroke={darkMode ? '#374151' : '#E5E7EB'} />
          <XAxis 
            dataKey="day" 
            stroke={darkMode ? '#9CA3AF' : '#6B7280'} 
            style={{ fontSize: '11px' }}
            interval={2}
          />
          <YAxis 
            stroke={darkMode ? '#9CA3AF' : '#6B7280'} 
            style={{ fontSize: '11px' }}
            label={{ value: 'Story Points', angle: -90, position: 'insideLeft', style: { fontSize: '11px' } }}
          />
          <Tooltip 
            contentStyle={{ 
              backgroundColor: darkMode ? '#1F2937' : '#FFFFFF',
              border: `1px solid ${darkMode ? '#374151' : '#E5E7EB'}`,
              borderRadius: '6px',
              fontSize: '12px'
            }}
          />
          
          {/* Ideal burn line */}
          <Line 
            type="monotone" 
            dataKey="ideal" 
            stroke="#9CA3AF" 
            strokeWidth={2} 
            strokeDasharray="5 5"
            dot={false}
            name="Ideal"
          />
          
          {/* Actual burn line */}
          <Line 
            type="monotone" 
            dataKey="actual" 
            stroke="#F97316" 
            strokeWidth={3}
            dot={{ fill: '#F97316', r: 3 }}
            name="Actual"
          />
          
          {/* Current day marker */}
          <ReferenceLine 
            x={`Day ${currentDay}`} 
            stroke={darkMode ? '#6B7280' : '#9CA3AF'} 
            strokeDasharray="3 3"
            label={{ value: 'Today', position: 'top', fill: darkMode ? '#9CA3AF' : '#6B7280', fontSize: 11 }}
          />
        </LineChart>
      </ResponsiveContainer>
      
      {/* Legend & Stats */}
      <div className="mt-3 flex items-center justify-between text-xs">
        <div className="flex gap-4">
          <div className="flex items-center gap-1.5">
            <div className="w-3 h-0.5 bg-gray-400 rounded" style={{ borderTop: '2px dashed #9CA3AF' }} />
            <span className="text-gray-600 dark:text-gray-400">Ideal</span>
          </div>
          <div className="flex items-center gap-1.5">
            <div className="w-3 h-0.5 bg-orange-500 rounded" />
            <span className="text-gray-600 dark:text-gray-400">Actual</span>
          </div>
        </div>
        <div className="text-gray-500 dark:text-gray-400">
          {burndownData[currentDay].actual} points remaining
        </div>
      </div>
    </div>
  );
};
