# BranchMind - AI-Powered JIRA Task Tracker

**Turn-key backend** for tracking JIRA tasks with Git webhook integration, Slack notifications, and a beautiful React dashboard.

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
cp .env.example .env
docker compose up --build
```

Backend available at http://localhost:8000/docs

### Option 2: Local Python

```bash
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload

# Linux/Mac  
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

## 📁 Project Structure

```
branchmind-backend/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── schemas.py          # Pydantic models
│   └── services/
│       ├── store.py        # In-memory data store
│       ├── slack_client.py # Slack integration
│       ├── jira_client.py  # JIRA integration
│       ├── git_client.py   # Webhook parsing
│       └── llm.py          # Optional LLM integration
├── dashboard/              # React UI (separate)
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
└── .env.example
```

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/status/all` | GET | Get all progress items |
| `/approve/merge/{jira_key}` | POST | Approve & merge |
| `/webhooks/git` | POST | Receive Git webhooks |

## 🎨 Frontend Setup

In your React dashboard:

```bash
cd dashboard
echo "VITE_BACKEND_URL=http://localhost:8000" > .env
npm install
npm run dev
```

Dashboard runs on http://localhost:5173

## ⚙️ Configuration

Copy `.env.example` to `.env` and configure:

```bash
# Server
PORT=8000
APP_ENV=dev
FRUGAL_MODE=true

# Slack (optional)
SLACK_BOT_TOKEN=xoxb-your-token
SLACK_CHANNEL_ID=C1234567890

# JIRA (optional)
JIRA_BASE_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your-api-token
```

## 🧪 Testing

```bash
# Health check
curl http://localhost:8000/health

# Get all items  
curl http://localhost:8000/status/all

# Approve merge
curl -X POST http://localhost:8000/approve/merge/BRANCH-123

# Webhook test
curl -X POST http://localhost:8000/webhooks/git \
  -H "Content-Type: application/json" \
  -d '{"ref": "refs/heads/BRANCH-123-feature", "head_commit": {"id": "abc123", "message": "feat: add feature"}}'
```

## 📦 Tech Stack

- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation  
- **httpx** - Async HTTP client
- **Uvicorn** - ASGI server
- **Docker** - Containerization

## 🔧 Development

Start with hot reload:
```bash
uvicorn backend.app:app --reload --host 0.0.0.0 --port 8000
```

API docs auto-generated at http://localhost:8000/docs

## 📝 License

MIT
