import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts";

/**
 * Velocity Chart Component
 * Displays commit velocity trend over time using a line chart
 * 
 * @param {Array} data - Chart data [{date: "2025-10-20", commits: 6}, ...]
 * @param {boolean} darkMode - Dark mode flag (optional, auto-detects from parent)
 */
export default function VelocityChart({ data = [], darkMode }) {
  // Auto-detect dark mode from document if not provided
  const isDark = darkMode ?? document.documentElement.classList.contains('dark');

  return (
    <div className="bg-white dark:bg-zinc-900 border border-gray-200 dark:border-zinc-800 rounded-2xl p-4">
      <div className="text-sm font-semibold mb-4 text-gray-700 dark:text-zinc-300">
        Velocity (commits/week)
      </div>
      <ResponsiveContainer width="100%" height={200}>
        <LineChart data={data}>
          <CartesianGrid 
            strokeDasharray="3 3" 
            stroke={isDark ? '#3F3F46' : '#E5E7EB'} 
          />
          <XAxis 
            dataKey="date" 
            stroke={isDark ? '#71717A' : '#6B7280'}
            style={{ fontSize: '12px' }}
          />
          <YAxis 
            allowDecimals={false}
            stroke={isDark ? '#71717A' : '#6B7280'}
            style={{ fontSize: '12px' }}
          />
          <Tooltip 
            contentStyle={{
              backgroundColor: isDark ? '#18181B' : '#FFFFFF',
              border: `1px solid ${isDark ? '#3F3F46' : '#E5E7EB'}`,
              borderRadius: '8px',
              fontSize: '12px'
            }}
            labelStyle={{ color: isDark ? '#A1A1AA' : '#6B7280' }}
          />
          <Line 
            type="monotone" 
            dataKey="commits" 
            stroke="#3B82F6" 
            strokeWidth={2}
            dot={{ fill: '#3B82F6', r: 4 }}
            activeDot={{ r: 6 }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
