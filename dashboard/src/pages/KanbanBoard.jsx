import { useState, useEffect } from 'react'
import { api } from '../api'
import TicketCard from '../components/TicketCard'

const STATUSES = ['To Do', 'In Progress', 'In Review', 'Done']

export default function KanbanBoard() {
  const [tickets, setTickets] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadTickets()
    
    // Poll every 5 seconds
    const interval = setInterval(loadTickets, 5000)
    return () => clearInterval(interval)
  }, [])

  const loadTickets = async () => {
    try {
      const data = await api.getAllTickets()
      setTickets(data)
    } catch (error) {
      console.error('Failed to load tickets:', error)
    } finally {
      setLoading(false)
    }
  }

  const getTicketsByStatus = (status) => {
    return tickets.filter(t => t.state?.status === status)
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-gray-500">Loading...</div>
      </div>
    )
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Kanban Board</h1>
        <p className="text-gray-500 text-sm mt-1">
          {tickets.length} ticket{tickets.length !== 1 ? 's' : ''} • Auto-refreshing every 5s
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {STATUSES.map((status) => {
          const statusTickets = getTicketsByStatus(status)
          
          return (
            <div key={status} className="flex flex-col">
              <div className="mb-3 flex items-center justify-between">
                <h2 className="font-semibold text-gray-700">{status}</h2>
                <span className="bg-gray-200 text-gray-600 text-xs font-medium px-2 py-1 rounded-full">
                  {statusTickets.length}
                </span>
              </div>
              
              <div className="flex-1 bg-gray-100 rounded-lg p-3 min-h-[200px]">
                <div className="space-y-3">
                  {statusTickets.length === 0 ? (
                    <div className="text-center text-gray-400 text-sm py-8">
                      No tickets
                    </div>
                  ) : (
                    statusTickets.map((ticket) => (
                      <TicketCard key={ticket.jira_key} ticket={ticket} />
                    ))
                  )}
                </div>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
