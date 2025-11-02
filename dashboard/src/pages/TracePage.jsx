import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import { api } from '../api'

export default function TracePage() {
  const { jiraKey } = useParams()
  const [status, setStatus] = useState(null)
  const [traces, setTraces] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
    
    // Poll every 5 seconds
    const interval = setInterval(loadData, 5000)
    return () => clearInterval(interval)
  }, [jiraKey])

  const loadData = async () => {
    try {
      const [statusData, tracesData] = await Promise.all([
        api.getStatus(jiraKey),
        api.getTraces(jiraKey)
      ])
      
      setStatus(statusData)
      setTraces(tracesData.traces || [])
    } catch (error) {
      console.error('Failed to load data:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-gray-500">Loading...</div>
      </div>
    )
  }

  if (!status) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-gray-900 mb-2">Not Found</h1>
          <p className="text-gray-500 mb-4">No data found for {jiraKey}</p>
          <Link to="/" className="text-blue-600 hover:text-blue-800">
            ← Back to Kanban
          </Link>
        </div>
      </div>
    )
  }

  const { state } = status
  const {
    summary = 'No summary',
    progress_percent = 0,
    total_subtasks = 0,
    completed_subtasks = 0,
    branch = 'N/A',
    status: ticketStatus = 'Unknown'
  } = state

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-6">
        <Link to="/" className="text-blue-600 hover:text-blue-800 text-sm mb-2 inline-block">
          ← Back to Kanban
        </Link>
        
        <div className="flex items-start justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{jiraKey}</h1>
            <p className="text-gray-600 mt-1">{summary}</p>
          </div>
          <span className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-medium">
            {ticketStatus}
          </span>
        </div>
      </div>

      {/* Progress Overview */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 mb-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Progress Overview</h2>
        
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
          <div>
            <div className="text-sm text-gray-500">Progress</div>
            <div className="text-2xl font-bold text-gray-900">{progress_percent.toFixed(0)}%</div>
          </div>
          <div>
            <div className="text-sm text-gray-500">Subtasks</div>
            <div className="text-2xl font-bold text-gray-900">
              {completed_subtasks}/{total_subtasks}
            </div>
          </div>
          <div className="col-span-2">
            <div className="text-sm text-gray-500 mb-1">Branch</div>
            <code className="text-sm text-gray-700 bg-gray-50 px-2 py-1 rounded">
              {branch}
            </code>
          </div>
        </div>

        <div className="w-full bg-gray-200 rounded-full h-3">
          <div
            className="bg-blue-600 h-3 rounded-full transition-all"
            style={{ width: `${progress_percent}%` }}
          />
        </div>
      </div>

      {/* Trace Timeline */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">
          Agent Steps Timeline
          <span className="text-sm font-normal text-gray-500 ml-2">
            ({traces.length} {traces.length === 1 ? 'entry' : 'entries'})
          </span>
        </h2>

        {traces.length === 0 ? (
          <div className="text-center text-gray-400 py-8">
            No trace entries yet
          </div>
        ) : (
          <div className="relative">
            {/* Timeline line */}
            <div className="absolute left-4 top-0 bottom-0 w-0.5 bg-gray-200" />

            <div className="space-y-6">
              {traces.map((trace, index) => (
                <div key={trace.id} className="relative pl-10">
                  {/* Timeline dot */}
                  <div className="absolute left-2.5 top-1.5 w-3 h-3 bg-blue-600 rounded-full border-2 border-white" />

                  <div className="bg-gray-50 rounded-lg p-4">
                    <div className="flex justify-between items-start mb-2">
                      <div className="text-sm font-medium text-gray-900">
                        {trace.message}
                      </div>
                      <div className="text-xs text-gray-500 ml-2 flex-shrink-0">
                        {new Date(trace.created_at).toLocaleString()}
                      </div>
                    </div>

                    {trace.metadata && Object.keys(trace.metadata).length > 0 && (
                      <div className="mt-2 text-xs text-gray-600">
                        <details>
                          <summary className="cursor-pointer hover:text-gray-900">
                            Metadata
                          </summary>
                          <pre className="mt-2 bg-white p-2 rounded border border-gray-200 overflow-x-auto">
                            {JSON.stringify(trace.metadata, null, 2)}
                          </pre>
                        </details>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
