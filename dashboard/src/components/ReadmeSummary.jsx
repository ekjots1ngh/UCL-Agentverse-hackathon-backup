import { Code, Users, Award, Star, GitFork } from 'lucide-react';

export const ReadmeSummary = ({ summary, darkMode }) => {
  // Default tech stack with icons
  const techStack = summary?.techStack || ['Python', 'FastAPI', 'React', 'Tailwind CSS'];
  const contributors = summary?.contributors || ['Alice', 'Bob', 'Charlie'];
  const description = summary?.description || 'Multi-agent AI platform for intelligent project management';

  const techIcons = {
    'Python': '🐍',
    'FastAPI': '⚡',
    'React': '⚛️',
    'Tailwind CSS': '🎨',
    'TypeScript': '📘',
    'Node.js': '🟢',
    'Git': '🔀',
    'Docker': '🐳'
  };

  return (
    <div className="bg-gradient-to-br from-indigo-50 to-blue-50 dark:from-indigo-950/30 dark:to-blue-950/30 rounded-2xl border border-indigo-200 dark:border-indigo-800 p-4 shadow-sm">
      <div className="flex items-center gap-2 mb-3">
        <Code className="w-4 h-4 text-indigo-600 dark:text-indigo-400" />
        <h3 className="text-sm font-semibold text-gray-900 dark:text-white">Project Overview</h3>
      </div>

      {/* Description */}
      <p className="text-sm text-gray-700 dark:text-gray-300 mb-4">
        {description}
      </p>

      {/* Tech Stack */}
      <div className="mb-4">
        <div className="flex items-center gap-2 mb-2">
          <Award className="w-3.5 h-3.5 text-gray-600 dark:text-gray-400" />
          <h4 className="text-xs font-semibold text-gray-600 dark:text-gray-400">Tech Stack</h4>
        </div>
        <div className="flex flex-wrap gap-2">
          {techStack.map((tech, idx) => (
            <div 
              key={idx}
              className="flex items-center gap-1.5 px-3 py-1.5 bg-white dark:bg-gray-800 rounded-full border border-gray-200 dark:border-gray-700 text-xs font-medium"
            >
              <span>{techIcons[tech] || '💻'}</span>
              <span className="text-gray-900 dark:text-white">{tech}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Contributors */}
      <div className="mb-4">
        <div className="flex items-center gap-2 mb-2">
          <Users className="w-3.5 h-3.5 text-gray-600 dark:text-gray-400" />
          <h4 className="text-xs font-semibold text-gray-600 dark:text-gray-400">Contributors</h4>
        </div>
        <div className="flex -space-x-2">
          {contributors.map((contributor, idx) => (
            <div 
              key={idx}
              className="w-8 h-8 rounded-full bg-gradient-to-br from-blue-500 to-purple-500 flex items-center justify-center text-white text-xs font-bold border-2 border-white dark:border-gray-800"
              title={contributor}
            >
              {contributor[0]}
            </div>
          ))}
        </div>
      </div>

      {/* Badges */}
      <div className="flex flex-wrap gap-2">
        <div className="flex items-center gap-1 px-2 py-1 bg-yellow-100 dark:bg-yellow-900/30 border border-yellow-300 dark:border-yellow-700 rounded-full text-xs">
          <Star className="w-3 h-3 text-yellow-600 dark:text-yellow-400" />
          <span className="text-yellow-700 dark:text-yellow-300 font-medium">42 stars</span>
        </div>
        <div className="flex items-center gap-1 px-2 py-1 bg-blue-100 dark:bg-blue-900/30 border border-blue-300 dark:border-blue-700 rounded-full text-xs">
          <GitFork className="w-3 h-3 text-blue-600 dark:text-blue-400" />
          <span className="text-blue-700 dark:text-blue-300 font-medium">12 forks</span>
        </div>
        <div className="px-2 py-1 bg-green-100 dark:bg-green-900/30 border border-green-300 dark:border-green-700 rounded-full text-xs">
          <span className="text-green-700 dark:text-green-300 font-medium">MIT License</span>
        </div>
      </div>
    </div>
  );
};
