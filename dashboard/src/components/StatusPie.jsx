import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer } from "recharts";

/**
 * Status Pie Chart Component
 * Displays task status distribution using a pie chart
 * 
 * @param {object} counts - Status counts {todo, inProgress, inReview, done}
 * @param {array} data - Alternative: direct data array [{name, value}, ...]
 * @param {boolean} darkMode - Dark mode flag (optional, auto-detects)
 */
export default function StatusPie({ counts, data, darkMode }) {
  // Auto-detect dark mode from document if not provided
  const isDark = darkMode ?? document.documentElement.classList.contains('dark');

  // Build data from counts or use provided data
  const chartData = data || [
    { name: "To Do", value: counts?.todo || 0 },
    { name: "In Progress", value: counts?.inProgress || 0 },
    { name: "In Review", value: counts?.inReview || 0 },
    { name: "Done", value: counts?.done || 0 },
  ];

  // Color scheme matching status colors
  const COLORS = ['#9CA3AF', '#3B82F6', '#F59E0B', '#10B981'];
  
  const colorMap = {
    'To Do': '#9CA3AF',       // Gray
    'In Progress': '#3B82F6',  // Blue
    'In Review': '#F59E0B',    // Yellow
    'Done': '#10B981'          // Green
  };

  return (
    <div className="bg-white dark:bg-zinc-900 border border-gray-200 dark:border-zinc-800 rounded-2xl p-4 h-64">
      <div className="text-sm font-semibold mb-2 text-gray-700 dark:text-zinc-300">
        Status distribution
      </div>
      <ResponsiveContainer width="100%" height="100%">
        <PieChart>
          <Pie 
            data={chartData} 
            dataKey="value" 
            nameKey="name" 
            cx="50%"
            cy="50%"
            outerRadius={80} 
            label={({ name, value }) => value > 0 ? `${name}: ${value}` : ''}
            labelLine={false}
          >
            {chartData.map((entry, i) => (
              <Cell 
                key={`cell-${i}`} 
                fill={colorMap[entry.name] || COLORS[i % COLORS.length]} 
              />
            ))}
          </Pie>
          <Tooltip 
            contentStyle={{
              backgroundColor: isDark ? '#18181B' : '#FFFFFF',
              border: `1px solid ${isDark ? '#3F3F46' : '#E5E7EB'}`,
              borderRadius: '8px',
              fontSize: '12px'
            }}
            labelStyle={{ color: isDark ? '#A1A1AA' : '#6B7280' }}
          />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
