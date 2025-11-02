# Agentverse Hackathon - JIRA Agent System

Full-stack system for automating JIRA workflow with Git webhooks, agent orchestration, and human-in-loop approvals.

## Architecture

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│ GitHub/     │────────>│   FastAPI    │────────>│    JIRA     │
│ GitLab      │ webhook │   Backend    │   API   │   Cloud     │
└─────────────┘         └──────┬───────┘         └─────────────┘
                               │
                               │ SQLite
                               ▼
                        ┌──────────────┐
                        │   Dashboard  │<────────┐
                        │   (React)    │  Human  │
                        └──────────────┘ Approval│
                               │                 │
                               ▼                 │
                        ┌──────────────┐         │
                        │    Slack     │─────────┘
                        │     Bot      │
                        └──────────────┘
```

## Components

### Backend (FastAPI + Python)

Located in `backend/`

**Endpoints:**
- `POST /webhooks/git` - Receive GitHub/GitLab webhooks
- `GET /status/{jira_key}` - Get progress for a JIRA ticket
- `GET /traces/{jira_key}` - Get trace timeline for a ticket
- `POST /approve/merge/{jira_key}` - Human approval gate for merging

**Services:**
- `services/store.py` - SQLite wrapper with migrations
- `services/jira_client.py` - JIRA Cloud REST API client
- `services/git_client.py` - Git diff fetching (GitHub/GitLab/local)
- `services/slack_client.py` - Slack notifications and progress cards

**Database Tables:**
- `events` - Webhook events
- `progress` - Ticket progress state (keyed by JIRA key)
- `traces` - Agent step timeline

### Dashboard (React + Vite + Tailwind)

Located in `dashboard/`

**Pages:**
- `/` - Kanban board (To Do, In Progress, In Review, Done)
- `/trace/:jiraKey` - Trace timeline with agent steps

**Features:**
- Auto-refresh every 5 seconds
- Progress bars and subtask counts
- "Approve →" button for human-in-loop
- View trace button linking to timeline

## Setup

### 1. Backend Setup

```powershell
# Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Create .env from example
cp .env.example .env

# Edit .env and add your credentials:
# - WEBHOOK_SECRET
# - JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN
# - GITHUB_TOKEN (optional)
# - GITLAB_TOKEN (optional)
# - SLACK_BOT_TOKEN (optional)

# Run the server
.\run_uvicorn.ps1
# Or manually:
python -m uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload
```

Backend will be available at http://localhost:8000

### 2. Dashboard Setup

```powershell
cd dashboard

# Install dependencies
npm install

# Create .env
cp .env.example .env

# Start dev server
npm run dev
```

Dashboard will be available at http://localhost:5173

## Configuration

### Required Environment Variables

**Backend (.env):**
- `WEBHOOK_SECRET` - Shared secret for webhook validation
- `JIRA_BASE_URL` - Your Atlassian domain (e.g., https://yourcompany.atlassian.net)
- `JIRA_EMAIL` - Your Atlassian account email
- `JIRA_API_TOKEN` - JIRA API token (create at https://id.atlassian.com/manage-profile/security/api-tokens)

**Optional:**
- `GITHUB_TOKEN` - For private repos or auto-merge
- `GITLAB_TOKEN` - For private repos or auto-merge
- `SLACK_BOT_TOKEN` - For Slack notifications
- `AUTO_MERGE=true` - Enable automatic PR/MR merging after approval

**Dashboard (.env):**
- `VITE_API_URL` - Backend URL (default: http://localhost:8000)

## Features

### ✅ Webhook Processing
- Validates GitHub (HMAC-SHA256) and GitLab (token) signatures
- Parses push events and PR/MR events
- Extracts repo, branch, commit messages, changed files
- Stores normalized events in SQLite

### ✅ JIRA Integration
- Parse JIRA keys from branch names (e.g., `PROJ-123-feature`)
- Fetch issue details with checklist parsing (`- [ ]` format)
- Transition issues between states
- Add comments to tickets

### ✅ Git Diff Fetching
- GitHub/GitLab REST APIs
- Local GitPython support
- Unified diff format with line counts
- Summarize diffs for LLM consumption

### ✅ Slack Notifications
- Rich progress cards with Block Kit
- Progress bars with emoji
- "Request Merge" action buttons
- Error notifications

### ✅ Human-in-Loop Approval
- Dashboard "Approve →" button
- Logs approval trace
- Updates progress state
- Transitions JIRA to "In Review"
- Optional auto-merge to GitHub/GitLab

### ✅ Trace Timeline
- Vertical timeline of agent steps
- Timestamps and metadata
- Real-time updates via polling

## API Documentation

Once the backend is running, visit:
- OpenAPI docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Development

### Backend Testing

```powershell
# Test webhook endpoint (replace SECRET and payload)
curl -X POST http://localhost:8000/webhooks/git `
  -H "Content-Type: application/json" `
  -H "X-Gitlab-Token: SECRET" `
  --data "@sample_payload.json"

# Get status
curl http://localhost:8000/status/PROJ-123

# Get traces
curl http://localhost:8000/traces/PROJ-123

# Approve merge
curl -X POST http://localhost:8000/approve/merge/PROJ-123
```

### Database Location

SQLite database is created at `backend/data.db` by default (configurable via `DB_PATH`).

To inspect:
```powershell
sqlite3 backend/data.db
.tables
SELECT * FROM progress;
SELECT * FROM traces;
```

## Production Deployment

### Backend
- Use a production ASGI server (uvicorn with workers or gunicorn)
- Switch to PostgreSQL for better concurrency
- Set up HTTPS/TLS
- Configure CORS for your dashboard domain
- Use environment-specific .env files

### Dashboard
```bash
npm run build
# Deploy dist/ to static hosting (Vercel, Netlify, S3, etc.)
```

### Security
- Keep all API tokens in .env (never commit)
- Rotate webhook secrets regularly
- Use HTTPS for all webhook endpoints
- Validate all incoming webhook signatures

## License

MIT
