# Agent Dashboard

React dashboard for monitoring JIRA tickets and agent progress.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Create `.env` file from example:
```bash
cp .env.example .env
```

3. Start development server:
```bash
npm run dev
```

The dashboard will be available at http://localhost:5173

## Features

- **Kanban Board** (`/`) - View all tickets organized by status (To Do, In Progress, In Review, Done)
- **Trace Timeline** (`/trace/:jiraKey`) - View detailed agent steps and progress for a specific ticket
- **Auto-refresh** - Data refreshes every 5 seconds
- **Approve Merge** - Human-in-loop approval button for tickets ready to merge

## Environment Variables

- `VITE_API_URL` - Backend API URL (default: `http://localhost:8000`)

## Build for Production

```bash
npm run build
```

Built files will be in the `dist/` directory.
