/**
 * Badge Component
 * Small colored pill for status, priority, or tags
 * 
 * @param {string} variant - Color variant (success, warning, error, info, gray)
 * @param {React.ReactNode} children - Badge content
 * @param {React.ReactNode} icon - Optional icon
 */
export default function Badge({ variant = 'gray', children, icon }) {
  const variants = {
    success: 'bg-green-100 dark:bg-green-900/30 text-green-700 dark:text-green-400',
    warning: 'bg-yellow-100 dark:bg-yellow-900/30 text-yellow-700 dark:text-yellow-400',
    error: 'bg-red-100 dark:bg-red-900/30 text-red-700 dark:text-red-400',
    info: 'bg-blue-100 dark:bg-blue-900/30 text-blue-700 dark:text-blue-400',
    gray: 'bg-gray-100 dark:bg-zinc-800 text-gray-700 dark:text-zinc-400'
  };

  return (
    <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium ${variants[variant]}`}>
      {icon}
      {children}
    </span>
  );
}
