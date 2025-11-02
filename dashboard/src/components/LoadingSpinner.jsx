/**
 * Loading Spinner & Skeleton Components
 * Adds polish with smooth loading states
 */

export function LoadingSpinner({ size = 'md' }) {
  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-8 h-8',
    lg: 'w-12 h-12',
  };

  return (
    <div className="flex items-center justify-center">
      <div className={`${sizeClasses[size]} border-4 border-gray-200 dark:border-gray-700 border-t-blue-500 rounded-full animate-spin`}></div>
    </div>
  );
}

export function SkeletonCard() {
  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-sm p-6 animate-pulse">
      <div className="flex items-center justify-between mb-4">
        <div className="h-6 bg-gray-200 dark:bg-gray-700 rounded w-1/3"></div>
        <div className="h-5 bg-gray-200 dark:bg-gray-700 rounded-full w-20"></div>
      </div>
      <div className="space-y-3">
        <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-full"></div>
        <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-5/6"></div>
        <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-4/6"></div>
      </div>
    </div>
  );
}

export function SkeletonKPI() {
  return (
    <div className="bg-gradient-to-br from-blue-50 to-blue-100 dark:from-blue-900/20 dark:to-blue-800/20 rounded-2xl shadow-sm p-6 animate-pulse">
      <div className="flex items-center gap-3 mb-3">
        <div className="w-10 h-10 bg-blue-200 dark:bg-blue-700 rounded-full"></div>
        <div className="h-5 bg-blue-200 dark:bg-blue-700 rounded w-24"></div>
      </div>
      <div className="h-8 bg-blue-200 dark:bg-blue-700 rounded w-16 mb-2"></div>
      <div className="h-3 bg-blue-200 dark:bg-blue-700 rounded w-32"></div>
    </div>
  );
}

export function SkeletonChart() {
  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-sm p-6 animate-pulse">
      <div className="h-6 bg-gray-200 dark:bg-gray-700 rounded w-1/4 mb-6"></div>
      <div className="space-y-4">
        {[...Array(5)].map((_, i) => (
          <div key={i} className="flex items-center gap-4">
            <div className="h-8 bg-gray-200 dark:bg-gray-700 rounded flex-1" style={{ width: `${Math.random() * 40 + 60}%` }}></div>
          </div>
        ))}
      </div>
    </div>
  );
}

export function SkeletonInsight() {
  return (
    <div className="bg-blue-50 dark:bg-blue-900/20 rounded-xl p-4 animate-pulse">
      <div className="flex gap-3">
        <div className="w-6 h-6 bg-blue-200 dark:bg-blue-700 rounded-full flex-shrink-0"></div>
        <div className="flex-1 space-y-2">
          <div className="h-4 bg-blue-200 dark:bg-blue-700 rounded w-3/4"></div>
          <div className="h-3 bg-blue-200 dark:bg-blue-700 rounded w-full"></div>
          <div className="h-3 bg-blue-200 dark:bg-blue-700 rounded w-5/6"></div>
        </div>
      </div>
    </div>
  );
}
