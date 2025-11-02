/**
 * Input Panel Component
 * Reusable panel with input field and action button
 * 
 * @param {string} title - Panel title
 * @param {string} placeholder - Input placeholder text
 * @param {string} buttonText - Button label
 * @param {string} value - Input value
 * @param {function} onChange - Input change handler
 * @param {function} onSubmit - Submit handler
 * @param {boolean} loading - Loading state
 * @param {React.ReactNode} children - Optional content to display below
 */
export default function InputPanel({ 
  title, 
  placeholder, 
  buttonText = "Submit",
  buttonColor = "blue",
  value, 
  onChange, 
  onSubmit,
  loading = false,
  children 
}) {
  const colorClasses = {
    blue: 'bg-blue-600 hover:bg-blue-700',
    purple: 'bg-purple-600 hover:bg-purple-700',
    green: 'bg-emerald-600 hover:bg-emerald-700',
    gray: 'bg-gray-600 hover:bg-gray-700'
  };

  return (
    <div className="bg-white dark:bg-zinc-900 border border-gray-200 dark:border-zinc-800 rounded-xl p-4">
      <h3 className="text-sm font-semibold mb-3 text-gray-700 dark:text-zinc-300">
        {title}
      </h3>
      <div className="space-y-3">
        <input
          type="text"
          placeholder={placeholder}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && onSubmit()}
          className="w-full px-3 py-2 rounded-lg border border-gray-300 dark:border-zinc-700 bg-white dark:bg-zinc-800 text-gray-900 dark:text-white text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors"
        />
        <button
          onClick={onSubmit}
          disabled={loading}
          className={`w-full px-4 py-2 ${colorClasses[buttonColor]} text-white rounded-lg font-medium text-sm disabled:opacity-50 transition-colors`}
        >
          {loading ? 'Loading...' : buttonText}
        </button>
        {children}
      </div>
    </div>
  );
}
