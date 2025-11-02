const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const api = {
  async getStatus(jiraKey) {
    const response = await fetch(`${API_URL}/status/${jiraKey}`)
    if (!response.ok) {
      if (response.status === 404) return null
      throw new Error('Failed to fetch status')
    }
    return response.json()
  },

  async getTraces(jiraKey) {
    const response = await fetch(`${API_URL}/traces/${jiraKey}`)
    if (!response.ok) {
      throw new Error('Failed to fetch traces')
    }
    return response.json()
  },

  async approveMerge(jiraKey) {
    const response = await fetch(`${API_URL}/approve/merge/${jiraKey}`, {
      method: 'POST',
    })
    if (!response.ok) {
      throw new Error('Failed to approve merge')
    }
    return response.json()
  },

  // Mock data for demo - replace with actual backend endpoints
  async getAllTickets() {
    // In production, this would be a real endpoint like GET /tickets
    // For now, we'll return mock data
    return [
      {
        jira_key: 'PROJ-123',
        state: {
          summary: 'Add user authentication',
          status: 'In Progress',
          progress_percent: 65,
          total_subtasks: 5,
          completed_subtasks: 3,
          branch: 'PROJ-123-auth-feature',
          last_commit: 'feat: implement JWT tokens',
          repo: 'owner/repo'
        },
        updated_at: new Date().toISOString()
      },
      {
        jira_key: 'PROJ-124',
        state: {
          summary: 'Fix database migration',
          status: 'To Do',
          progress_percent: 0,
          total_subtasks: 3,
          completed_subtasks: 0,
          branch: 'PROJ-124-db-fix',
          last_commit: null,
          repo: 'owner/repo'
        },
        updated_at: new Date().toISOString()
      },
      {
        jira_key: 'PROJ-125',
        state: {
          summary: 'Update API documentation',
          status: 'In Review',
          progress_percent: 100,
          total_subtasks: 2,
          completed_subtasks: 2,
          branch: 'PROJ-125-docs',
          last_commit: 'docs: update OpenAPI spec',
          repo: 'owner/repo'
        },
        updated_at: new Date().toISOString()
      }
    ]
  }
}
