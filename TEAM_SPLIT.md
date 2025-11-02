# Team Split Guide

This document outlines how to split the work across 4 team members for rapid parallel development.

## 🎨 Frontend Team (2 developers)

### FE1: KPI Strip + Charts + Insights List

**Files to work on:**
- `dashboard/src/App.jsx` (lines ~309-415)
- `dashboard/src/components/Kpi.jsx`
- `dashboard/src/components/VelocityChart.jsx`
- `dashboard/src/components/StatusPieChart.jsx`
- `dashboard/src/components/StatusPie.jsx`
- `dashboard/src/components/ChartContainer.jsx`
- `dashboard/src/components/InsightPanel.jsx`

**Responsibilities:**
- ✅ KPI cards (Tasks Done, Avg Completion, Assignees, Velocity)
- ✅ Velocity trend line chart (Recharts)
- ✅ Status distribution pie chart (Recharts)
- ✅ Insights panel with AI-generated recommendations
- ✅ Responsive grid layouts (grid-cols-2 lg:grid-cols-4)
- ✅ Dark mode support for all charts

**API Integration:**
```javascript
// Fetch metrics data
const response = await fetch(`${API_BASE}/metrics`);
const data = await response.json();
// Use: data.kpis, data.timeSeries, data.insights
```

**Key Features:**
- Rounded-2xl cards with shadow-sm
- Consistent p-4 padding, gap-4 spacing
- Muted grays (text-gray-500 dark:text-gray-400) for secondary text
- Icons from lucide-react (CheckCircle, TrendingUp, Users, Target, AlertCircle)

---

### FE2: Kanban + Card + Trace Drawer + Assistant Panel

**Files to work on:**
- `dashboard/src/App.jsx` (lines ~220-305, ~420-570)
- `dashboard/src/components/TaskCard.jsx`
- `dashboard/src/components/KanbanColumn.jsx`
- `dashboard/src/components/TraceDrawer.jsx`
- `dashboard/src/components/InputPanel.jsx`

**Responsibilities:**
- ✅ Top row input panels (GitLab, JIRA, Ask Agent)
- ✅ Kanban board with 4 columns (To Do, In Progress, In Review, Done)
- ✅ Task cards with priority/assignee/status icons
- ✅ Trace drawer (right slide-over with timeline)
- ✅ "No items" empty states
- ✅ Approve/merge button for tasks in review

**API Integration:**
```javascript
// Fetch all tasks
const response = await fetch(`${API_BASE}/status/all`);
const tasks = await response.json();

// Approve task
await fetch(`${API_BASE}/approve/merge/${jiraKey}`, { method: 'POST' });

// Ask agent
await fetch(`${API_BASE}/ask`, {
  method: 'POST',
  body: JSON.stringify({ question: "..." })
});
```

**Key Features:**
- Rounded-2xl cards with shadow-sm
- Icons: Flame (priority), User (assignee), CircleDot (status)
- Empty state: "No items" centered text
- Trace drawer with timeline dots and vertical line
- Loading states on buttons (disabled:opacity-50)

---

## ⚙️ Backend Team (2 developers)

### BE1: GET /metrics, POST /ask (Insight Generation, ETA Math)

**Files to work on:**
- `backend/app.py` (lines ~180-270)
- `backend/schemas.py`
- `backend/services/llm.py` (optional)

**Responsibilities:**
- ✅ GET `/metrics` endpoint
  - Calculate KPIs (tasksDone, avgCompletionPct, activeAssignees, sprintVelocityPctChange)
  - Generate time series data (velocity over last 7 days)
  - AI insights (blockers, velocity trends, recommendations)
- ✅ POST `/ask` endpoint
  - Accept natural language questions
  - Analyze current state (blockers, ETAs, progress)
  - Return intelligent answers
- ✅ ETA calculations based on progress rate
- ✅ Velocity trend analysis

**Example Response:**
```json
{
  "kpis": {
    "tasksDone": 1,
    "tasksTotal": 3,
    "avgCompletionPct": 47,
    "activeAssignees": 2,
    "sprintVelocityPctChange": 15
  },
  "timeSeries": {
    "velocity": [
      {"date": "2025-10-26", "commits": 2},
      {"date": "2025-10-27", "commits": 3}
    ]
  },
  "insights": [
    "Sprint velocity increased by 15% this week",
    "1 task is blocked and needs attention"
  ]
}
```

**Key Logic:**
- Velocity = commits in last 7 days
- Blocked = status hasn't changed in 3+ days
- ETA = remaining % / avg daily velocity

---

### BE2: GitLab README + Jira Sync + Webhook Parsing

**Files to work on:**
- `backend/app.py` (lines ~100-180, ~270-310)
- `backend/services/jira_client.py`
- `backend/services/git_client.py`

**Responsibilities:**
- ✅ POST `/tasks/{jira_key}/repo` endpoint
  - Accept GitLab repo URL
  - Fetch README.md
  - Extract tech stack, contributors, description
  - Store in RepoMetadata
- ✅ POST `/jira/sync?jql=...` endpoint
  - Search JIRA with JQL query
  - Parse issues (key, summary, status, priority, assignee, estimate)
  - Create/update tasks in store
- ✅ POST `/webhooks/git` endpoint
  - Parse Git webhook payload
  - Extract branch name
  - Parse JIRA key from branch (e.g., "feature/PROJ-123-description")
  - Update task with commit info

**Example README Parsing:**
```python
# Extract from markdown:
# - Tech stack (look for "Built with", "Technologies", etc.)
# - Contributors (look for "Contributors", "Authors", etc.)
# - Description (first paragraph or ## About section)
```

**Example JQL:**
```
project=ABC ORDER BY updated DESC
status IN ("To Do", "In Progress", "In Review")
assignee = currentUser()
```

**Webhook Parsing:**
```python
# Git webhook has:
# - ref: "refs/heads/feature/PROJ-123-add-auth"
# - commits: [{ sha, message, author, timestamp }]
# Extract: PROJ-123 from branch name
```

---

## 🚀 Integration Points

### API Base URL
```javascript
// Frontend
const API_BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000';
```

### Data Flow
1. **FE2** sends GitLab URL → **BE2** fetches README → stores metadata
2. **FE2** sends JQL query → **BE2** syncs JIRA → creates tasks
3. **BE2** receives Git webhook → updates task with commit
4. **FE1** fetches metrics → **BE1** calculates KPIs + insights
5. **FE2** displays Kanban → uses task data from **BE2**
6. **FE2** asks question → **BE1** generates intelligent answer

### Shared Data Models
```typescript
// ProgressItem
{
  jiraKey: string;
  title: string;
  status: "To Do" | "In Progress" | "In Review" | "Done";
  percent: number;
  priority: "High" | "Medium" | "Low";
  assignee: string;
  estimate: { story_points: number; hours: number };
  traces: Array<{ step: string; detail: string; timestamp: string }>;
  lastCommit: { sha: string; message: string };
  repoMetadata?: RepoMetadata;
}
```

---

## ✅ UX Checklist (All Teams)

- [x] **Light/dark toggle** - `class="dark"` on `<html>` + Tailwind dark: variants
- [x] **Rounded-2xl cards** - All containers use `rounded-2xl`
- [x] **Soft borders** - `border-gray-200 dark:border-gray-700`
- [x] **Subtle shadows** - `shadow-sm` on cards
- [x] **Consistent spacing** - `p-4` padding, `gap-4` grid gaps
- [x] **Muted grays** - `text-gray-500 dark:text-gray-400` for secondary text
- [x] **Icons** - Flame (priority), User (assignee), CircleDot (status)
- [x] **Empty states** - "No items" centered text

---

## 🔧 Development Setup

### Backend (BE1 + BE2)
```powershell
# Activate virtual environment
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run server (auto-reload)
py -m uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend (FE1 + FE2)
```powershell
# Install dependencies
cd dashboard
npm install

# Run dev server
npm run dev
```

### Test Endpoints
```bash
# Health check
curl http://127.0.0.1:8000/health

# Get all tasks
curl http://127.0.0.1:8000/status/all

# Get metrics
curl http://127.0.0.1:8000/metrics

# Ask question
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is blocking the sprint?"}'
```

---

## 📦 Deliverables

### FE1 Checklist
- [ ] KPI cards with live data
- [ ] Velocity line chart (Recharts)
- [ ] Status pie chart (Recharts)
- [ ] Insights list with bullet points
- [ ] Dark mode support
- [ ] Responsive design (mobile → desktop)

### FE2 Checklist
- [ ] GitLab input panel
- [ ] JIRA sync panel
- [ ] Ask Agent panel
- [ ] Kanban board (4 columns)
- [ ] Task cards with icons
- [ ] Trace drawer with timeline
- [ ] Empty states ("No items")
- [ ] Approve button functionality

### BE1 Checklist
- [ ] GET /metrics with KPIs
- [ ] Time series velocity calculation
- [ ] Insight generation logic
- [ ] POST /ask endpoint
- [ ] Blocker detection
- [ ] ETA calculation
- [ ] Response format matches frontend

### BE2 Checklist
- [ ] POST /tasks/{key}/repo endpoint
- [ ] README parsing (tech stack, contributors)
- [ ] POST /jira/sync with JQL
- [ ] JIRA API integration
- [ ] POST /webhooks/git endpoint
- [ ] Branch name → JIRA key parsing
- [ ] Commit data storage

---

## 🎯 Success Criteria

**Frontend works when:**
- Dashboard loads without errors
- KPIs update from `/metrics`
- Charts render with real data
- Kanban shows tasks from `/status/all`
- Trace drawer opens and shows timeline
- Ask Agent returns intelligent answers
- Dark mode toggles smoothly

**Backend works when:**
- `/metrics` returns KPIs + insights
- `/ask` answers questions intelligently
- `/jira/sync` creates tasks from JQL
- `/webhooks/git` updates tasks with commits
- README metadata is extracted correctly
- All endpoints have CORS enabled

**Integration works when:**
- Frontend fetches data from backend
- JIRA tasks appear in Kanban
- Git commits update task progress
- Insights reflect current state
- No CORS errors in browser console

---

## 🚢 Ready to Ship!

This architecture is designed for **parallel development** - all 4 developers can work simultaneously without blocking each other. Use this guide to stay aligned and ship fast! 🚀
