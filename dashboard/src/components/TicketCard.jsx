import { Link } from 'react-router-dom'
import { api } from '../api'
import { useState } from 'react'

export default function TicketCard({ ticket }) {
  const { jira_key, state } = ticket
  const [isApproving, setIsApproving] = useState(false)
  const [approved, setApproved] = useState(state.approved || false)

  const {
    summary = 'No summary',
    progress_percent = 0,
    total_subtasks = 0,
    completed_subtasks = 0,
    branch = 'N/A',
    last_commit = 'No commits',
    status = 'Unknown'
  } = state

  const handleApprove = async (e) => {
    e.preventDefault()
    e.stopPropagation()
    
    if (!confirm(`Approve merge for ${jira_key}?`)) return
    
    setIsApproving(true)
    try {
      await api.approveMerge(jira_key)
      setApproved(true)
      alert(`✅ Merge approved for ${jira_key}`)
    } catch (error) {
      alert(`Failed to approve: ${error.message}`)
    } finally {
      setIsApproving(false)
    }
  }

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4 hover:shadow-md transition-shadow">
      <div className="flex justify-between items-start mb-2">
        <Link
          to={`/trace/${jira_key}`}
          className="text-sm font-mono text-blue-600 hover:text-blue-800"
        >
          {jira_key}
        </Link>
        <span className={`px-2 py-1 rounded text-xs font-semibold ${
          approved ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-600'
        }`}>
          {approved ? '✓ Approved' : status}
        </span>
      </div>

      <h3 className="text-sm font-semibold text-gray-900 mb-3 line-clamp-2">
        {summary}
      </h3>

      <div className="space-y-2 mb-3">
        <div className="flex items-center justify-between text-xs text-gray-600">
          <span>Progress</span>
          <span className="font-medium">{progress_percent.toFixed(0)}%</span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className="bg-blue-600 h-2 rounded-full transition-all"
            style={{ width: `${progress_percent}%` }}
          />
        </div>

        <div className="text-xs text-gray-600">
          <span className="font-medium">{completed_subtasks}/{total_subtasks}</span> subtasks completed
        </div>

        <div className="text-xs">
          <div className="text-gray-500">Branch:</div>
          <code className="text-gray-700 bg-gray-50 px-1 py-0.5 rounded text-xs">
            {branch}
          </code>
        </div>

        {last_commit && (
          <div className="text-xs">
            <div className="text-gray-500">Last commit:</div>
            <div className="text-gray-700 truncate italic">
              {last_commit}
            </div>
          </div>
        )}
      </div>

      <div className="flex gap-2 pt-2 border-t border-gray-100">
        <Link
          to={`/trace/${jira_key}`}
          className="flex-1 text-center px-3 py-1.5 text-xs font-medium text-gray-700 bg-gray-100 hover:bg-gray-200 rounded transition-colors"
        >
          View Trace
        </Link>
        {!approved && progress_percent >= 80 && (
          <button
            onClick={handleApprove}
            disabled={isApproving}
            className="flex-1 px-3 py-1.5 text-xs font-medium text-white bg-green-600 hover:bg-green-700 disabled:bg-gray-400 rounded transition-colors"
          >
            {isApproving ? 'Approving...' : 'Approve →'}
          </button>
        )}
      </div>
    </div>
  )
}
