import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from "recharts";

/**
 * Status Distribution Pie Chart Component
 * Displays task status distribution using a pie chart
 * 
 * @param {Array} data - Chart data [{name: "To Do", value: 3}, ...]
 * @param {boolean} darkMode - Dark mode flag (optional, auto-detects from parent)
 */
export default function StatusPieChart({ data = [], darkMode }) {
  // Auto-detect dark mode from document if not provided
  const isDark = darkMode ?? document.documentElement.classList.contains('dark');

  // Color scheme matching status colors
  const COLORS = ['#9CA3AF', '#3B82F6', '#F59E0B', '#10B981'];
  
  const colorMap = {
    'To Do': '#9CA3AF',      // Gray
    'In Progress': '#3B82F6', // Blue
    'In Review': '#F59E0B',   // Yellow
    'Done': '#10B981'         // Green
  };

  return (
    <div className="bg-white dark:bg-zinc-900 border border-gray-200 dark:border-zinc-800 rounded-2xl p-4">
      <div className="text-sm font-semibold mb-4 text-gray-700 dark:text-zinc-300">
        Status Distribution
      </div>
      <ResponsiveContainer width="100%" height={200}>
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            labelLine={false}
            label={({ name, value }) => value > 0 ? `${name}: ${value}` : ''}
            outerRadius={80}
            fill="#8884d8"
            dataKey="value"
          >
            {data.map((entry, index) => (
              <Cell 
                key={`cell-${index}`} 
                fill={colorMap[entry.name] || COLORS[index % COLORS.length]} 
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
          />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
