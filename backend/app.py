import os
from datetime import datetime
from fastapi import FastAPI, HTTPException, Header, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from typing import Optional

from backend.services.store import Store
from backend.services.slack_client import Slack
from backend.services.jira_client import Jira
from backend.services.git_client import parse_branch_from_webhook
from backend.services.insights_generator import generate_smart_insights
from backend.services.agents import AgentCoordinator
from backend.services.llm_service import LLMService
from backend.services.events import event_broadcaster
from backend.schemas import ProgressItem, RepoMetadata, Estimate

APP_ENV = os.getenv("APP_ENV", "dev")
BACKEND_PORT = int(os.getenv("PORT", "8000"))
ALLOW_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
FRUGAL_MODE = os.getenv("FRUGAL_MODE", "true").lower() == "true"
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")

app = FastAPI(title="AgentVerse - Multi-Agent Intelligence System", version="2.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

store = Store()
slack = Slack()
jira = Jira()

# 🤖 Initialize Multi-Agent Coordinator
agent_coordinator = AgentCoordinator(frugal_mode=FRUGAL_MODE)

# 🧠 Initialize LLM Service (with graceful fallback)
llm_service = LLMService()

# --- Compelling Demo: AgentVerse Building Itself 🚀 ---
from backend.services.demo_data import seed_agentverse_story
if not store.list_all():
    seed_agentverse_story(store)

@app.get("/health")
def health():
    return {"ok": True, "env": APP_ENV, "frugal": FRUGAL_MODE}

@app.get("/agents/dashboard")
def get_agent_dashboard():
    """
    🤖 Multi-Agent Dashboard
    
    Shows real-time status of all AI agents and their collaboration
    
    Returns:
        - Coordinator status (initialization time, mode, active agents)
        - Individual agent statuses (name, role, total actions)
        - Recent activity traces from all agents
        - Collaboration count
    """
    return agent_coordinator.get_agent_dashboard()

@app.get("/agents/traces")
def get_agent_traces(limit: int = 10):
    """
    Get recent traces from all agents to visualize collaboration
    
    Query params:
        limit: Number of traces per agent (default 10)
    
    Returns traces organized by agent showing their actions and collaboration
    """
    return agent_coordinator.get_all_agent_traces(limit_per_agent=limit)

@app.post("/ai/generate-insight")
async def generate_ai_insight(request: Request):
    """
    🧠 Generate AI-powered insight using LLM or smart heuristics
    
    Request body:
        {"context": "analyze sprint velocity and blockers"}
    
    Returns:
        {
            "insight": "🚀 Sprint velocity improved by 12%...",
            "confidence": "high",
            "source": "llm" or "heuristic",
            "cost": "$0.0023"
        }
    """
    body = await request.json()
    context = body.get("context")
    
    all_items = store.list_all()
    tasks = [item.dict() for item in all_items]
    
    result = llm_service.generate_insight(tasks, context)
    return result

@app.post("/ai/query")
async def natural_language_query(request: Request):
    """
    🔍 Parse natural language query and filter tasks
    
    Request body:
        {"query": "Show me high priority tasks for Alice"}
    
    Returns:
        {
            "filters": {"assignee": "alice", "priority": "High"},
            "matched_tasks": [...],
            "source": "llm" or "keyword_matching"
        }
    """
    body = await request.json()
    query = body.get("query", "").strip()
    
    if not query:
        raise HTTPException(400, "Missing 'query' parameter")
    
    all_items = store.list_all()
    tasks = [item.dict() for item in all_items]
    
    # Parse query
    parse_result = llm_service.parse_natural_query(query, tasks)
    filters = parse_result["filters"]
    
    # Apply filters
    matched = tasks
    
    if "assignee" in filters:
        matched = [t for t in matched if t.get("assignee", "").lower() == filters["assignee"].lower()]
    
    if "priority" in filters:
        matched = [t for t in matched if t.get("priority") == filters["priority"]]
    
    if "status" in filters:
        matched = [t for t in matched if t.get("status") == filters["status"]]
    
    if "blocked" in filters and filters["blocked"]:
        matched = [t for t in matched if t.get("percent", 0) < 30]
    
    if "quick_wins" in filters and filters["quick_wins"]:
        matched = [t for t in matched if t.get("percent", 0) >= 80]
    
    if "jiraKey" in filters:
        matched = [t for t in matched if t.get("jiraKey") == filters["jiraKey"]]
    
    if "title" in filters:
        search_term = filters["title"].lower()
        matched = [t for t in matched if search_term in t.get("title", "").lower()]
    
    return {
        "query": query,
        "filters": filters,
        "matched_tasks": matched,
        "count": len(matched),
        "confidence": parse_result["confidence"],
        "source": parse_result["source"]
    }

@app.get("/ai/predict-eta/{jira_key}")
def predict_task_eta(jira_key: str):
    """
    📈 Predict ETA using ML regression
    
    Factors:
    - Current completion percentage
    - Historical velocity
    - Priority multiplier (High = faster, Low = slower)
    
    Returns predicted days to completion with confidence
    """
    item = store.get(jira_key)
    if not item:
        raise HTTPException(404, "Task not found")
    
    # Calculate historical velocity
    all_items = store.list_all()
    done_count = sum(1 for i in all_items if i.status == "Done")
    total_count = len(all_items)
    historical_velocity = (done_count / total_count * 10) if total_count else 5.0
    
    prediction = llm_service.predict_eta(item.dict(), historical_velocity)
    
    return {
        "jiraKey": jira_key,
        "title": item.title,
        "current_completion": f"{item.percent}%",
        **prediction
    }

@app.get("/ai/stats")
def get_ai_stats():
    """
    Get LLM service statistics (tokens used, cost, mode)
    """
    return llm_service.get_stats()

@app.get("/events/stream")
async def event_stream():
    """
    ⚡ Real-time event stream using Server-Sent Events
    
    Events emitted:
    - connected: Initial connection
    - task_updated: Task changed
    - agent_action: Agent performed action
    - insight_generated: New insight available
    - metrics_changed: KPIs updated
    
    Connect from frontend:
    ```javascript
    const eventSource = new EventSource('/events/stream');
    eventSource.addEventListener('task_updated', (e) => {
        const data = JSON.parse(e.data);
        // Update UI
    });
    ```
    """
    return StreamingResponse(
        event_broadcaster.subscribe(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"  # Disable nginx buffering
        }
    )

@app.get("/events/stats")
def get_event_stats():
    """
    Get event broadcaster statistics
    """
    return event_broadcaster.get_stats()

@app.get("/status/all")
def status_all():
    return [pi.dict() for pi in store.list_all()]

@app.get("/metrics")
def get_metrics():
    """
    Get comprehensive metrics for dashboard KPI cards and charts.
    
    Returns:
        - kpis: Key performance indicators (done/total tasks, avg completion, active assignees, velocity change)
        - timeSeries: Historical data for velocity and completion charts
        - readmeSummary: Project overview from repository metadata
        - insights: AI-generated or rule-based insights about the project
    """
    all_items = store.list_all()
    
    # === KPIs ===
    tasks_total = len(all_items)
    tasks_done = sum(1 for item in all_items if item.status == "Done")
    avg_completion_pct = int(sum(item.percent for item in all_items) / tasks_total) if tasks_total > 0 else 0
    
    # Active assignees (with tasks assigned)
    assignees = set(item.assignee for item in all_items if item.assignee)
    active_assignees = len(assignees)
    
    # Sprint velocity % change (simulated: compare current week vs last week story points completed)
    # For demo: calculate based on estimate velocity of Done vs In Progress tasks
    done_velocity = sum(item.estimate.velocity for item in all_items if item.status == "Done" and item.estimate)
    in_progress_velocity = sum(item.estimate.velocity for item in all_items if item.status == "In Progress" and item.estimate)
    sprint_velocity_pct_change = 12  # Demo value - in production, compare week-over-week
    
    kpis = {
        "tasksDone": tasks_done,
        "tasksTotal": tasks_total,
        "avgCompletionPct": avg_completion_pct,
        "activeAssignees": active_assignees,
        "sprintVelocityPctChange": sprint_velocity_pct_change
    }
    
    # === Time Series ===
    # Demo data - in production, query historical data from database
    time_series = {
        "velocity": [
            {"date": "2025-10-20", "commits": 6},
            {"date": "2025-10-27", "commits": 8},
            {"date": "2025-11-03", "commits": 9}
        ],
        "completion": [
            {"date": "2025-10-20", "pct": 40},
            {"date": "2025-10-27", "pct": 52},
            {"date": "2025-11-03", "pct": avg_completion_pct}
        ]
    }
    
    # === README Summary ===
    # Extract from first task with repo metadata, or provide default
    readme_summary = None
    for item in all_items:
        if item.repo and item.repo.readmeSummary:
            readme_summary = {
                "description": item.repo.readmeSummary.description,
                "techStack": item.repo.readmeSummary.techStack,
                "contributors": item.repo.readmeSummary.contributors
            }
            break
    
    if not readme_summary:
        # Default summary
        readme_summary = {
            "description": "Fast-track engineering team with automated Git → JIRA → Slack workflow",
            "techStack": ["Python", "FastAPI", "React"],
            "contributors": list(assignees) if assignees else ["alice", "bob", "carol"]
        }
    
    # === Insights (AI-Powered) ===
    # Use smart heuristics generator for actionable insights
    insights = generate_smart_insights(all_items)
    
    return {
        "kpis": kpis,
        "timeSeries": time_series,
        "readmeSummary": readme_summary,
        "insights": insights
    }

@app.post("/ask")
async def ask_agent(request: Request):
    """
    💬 ChatAgent - Interactive Q&A with multi-agent collaboration
    
    The ChatAgent works with InsightAgent to provide intelligent answers
    about sprint status, blockers, velocity, and recommendations.
    
    Request body:
        {"q": "What's blocking the current sprint?"}
    
    Response:
        {
            "answer": "🚧 2 high-priority tasks are blocked: AGV-102, AGV-104",
            "confidence": "high",
            "traces": [...agent collaboration traces...],
            "collaboration": "ChatAgent ↔ InsightAgent"
        }
    """
    body = await request.json()
    question = body.get("q", "").strip()
    
    if not question:
        raise HTTPException(400, "Missing 'q' parameter")
    
    all_items = store.list_all()
    tasks = [item.dict() for item in all_items]
    
    # Use ChatAgent with InsightAgent collaboration
    result = agent_coordinator.answer_user_question(question, tasks)
    
    return {
        "answer": result["response"]["answer"],
        "confidence": result["response"]["confidence"],
        "traces": result["traces"],
        "collaboration": result["collaboration"]
    }
    
    # === Helper: Calculate velocity (webhook_received traces per week) ===
    def calculate_velocity(items):
        """Count webhook_received traces in the last 7 days"""
        now = datetime.utcnow()
        week_ago = now.timestamp() - (7 * 24 * 60 * 60)
        
        webhook_count = 0
        for item in items:
            for trace in item.traces:
                if trace.get("step") == "webhook_received":
                    # Parse timestamp (simplified - assumes ISO format)
                    try:
                        ts_str = trace.get("ts", "")
                        # Basic ISO parsing (works for our format)
                        if "T" in ts_str:
                            ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00")).timestamp()
                            if ts >= week_ago:
                                webhook_count += 1
                    except:
                        pass
        
        return webhook_count
    
    # === Helper: Calculate ETA for a task ===
    def calculate_eta(item):
        """ETA = (1 - ratio) * 3 / max(1, velocity) days"""
        if not item.estimate:
            # Fallback: estimate from percent
            ratio = item.percent / 100.0
            velocity = 1
        else:
            ratio = item.estimate.ratio
            velocity = max(1, item.estimate.velocity)
        
        eta_days = (1 - ratio) * 3 / velocity
        return round(eta_days, 1)
    
    # === Analyze question and generate answer ===
    answer = ""
    
    # Question: What's blocking the sprint?
    if "block" in question or "stuck" in question or "risk" in question:
        blocked_tasks = [
            item for item in all_items 
            if item.status in ["To Do", "In Progress"] and item.percent < 30
        ]
        
        if not blocked_tasks:
            answer = "No significant blockers detected. All tasks are progressing normally."
        else:
            # Analyze common patterns in blocked tasks
            blocked_count = len(blocked_tasks)
            
            # Check for common blockers in subtasks
            common_blockers = {}
            for item in blocked_tasks:
                for subtask in item.subtasks:
                    if not subtask.get("done"):
                        label = subtask.get("label", "").lower()
                        # Identify common blocker patterns
                        if "migration" in label or "schema" in label:
                            common_blockers["schema migration"] = common_blockers.get("schema migration", 0) + 1
                        elif "db" in label or "database" in label:
                            common_blockers["database setup"] = common_blockers.get("database setup", 0) + 1
                        elif "api" in label or "endpoint" in label:
                            common_blockers["API development"] = common_blockers.get("API development", 0) + 1
                        elif "test" in label:
                            common_blockers["testing"] = common_blockers.get("testing", 0) + 1
                        elif "doc" in label:
                            common_blockers["documentation"] = common_blockers.get("documentation", 0) + 1
            
            if common_blockers:
                top_blocker = max(common_blockers.items(), key=lambda x: x[1])
                blocker_name, blocker_count = top_blocker
                
                # Calculate average ETA for blocked tasks
                avg_eta = sum(calculate_eta(item) for item in blocked_tasks) / len(blocked_tasks)
                
                answer = f"{blocker_count} ticket{'s are' if blocker_count > 1 else ' is'} blocked by missing {blocker_name}; ETA {avg_eta:.1f} days (heuristic)."
            else:
                answer = f"{blocked_count} task{'s are' if blocked_count > 1 else ' is'} stalled with <30% completion. Review recommended."
    
    # Question: Velocity / sprint progress
    elif "velocity" in question or "sprint" in question or "progress" in question:
        current_velocity = calculate_velocity(all_items)
        done_count = sum(1 for item in all_items if item.status == "Done")
        total_count = len(all_items)
        
        avg_completion = sum(item.percent for item in all_items) / total_count if total_count > 0 else 0
        
        answer = f"Current sprint velocity: {current_velocity} commits/week. "
        answer += f"{done_count}/{total_count} tasks completed ({avg_completion:.0f}% avg completion). "
        
        if current_velocity >= 8:
            answer += "Team is performing well above average! 🚀"
        elif current_velocity >= 5:
            answer += "Steady progress - on track for sprint goals."
        else:
            answer += "Velocity is low - consider removing blockers or adjusting scope."
    
    # Question: High priority tasks
    elif "high priority" in question or "urgent" in question or "critical" in question:
        high_priority = [item for item in all_items if item.priority == "High" and item.status != "Done"]
        
        if not high_priority:
            answer = "No high-priority tasks currently in flight. All urgent items are complete! ✅"
        else:
            task_summaries = []
            for item in high_priority:
                eta = calculate_eta(item)
                task_summaries.append(f"{item.jiraKey} ({item.percent}% done, ETA {eta}d)")
            
            answer = f"{len(high_priority)} high-priority task{'s' if len(high_priority) > 1 else ''}: "
            answer += ", ".join(task_summaries)
    
    # Question: Team workload / assignments
    elif "team" in question or "workload" in question or "assign" in question:
        assignee_workload = {}
        for item in all_items:
            if item.assignee and item.status != "Done":
                if item.assignee not in assignee_workload:
                    assignee_workload[item.assignee] = {"count": 0, "velocity": 0, "avg_completion": 0}
                
                assignee_workload[item.assignee]["count"] += 1
                if item.estimate:
                    assignee_workload[item.assignee]["velocity"] += item.estimate.velocity
                assignee_workload[item.assignee]["avg_completion"] += item.percent
        
        # Calculate averages
        for assignee, data in assignee_workload.items():
            data["avg_completion"] = int(data["avg_completion"] / data["count"])
        
        if not assignee_workload:
            answer = "All tasks are complete! No active assignments."
        else:
            workload_summaries = []
            for assignee, data in sorted(assignee_workload.items(), key=lambda x: x[1]["velocity"], reverse=True):
                workload_summaries.append(
                    f"{assignee}: {data['count']} task{'s' if data['count'] > 1 else ''} "
                    f"({data['velocity']}pts, {data['avg_completion']}% done)"
                )
            
            answer = "Team workload: " + "; ".join(workload_summaries)
    
    # Question: ETA / timeline
    elif "eta" in question or "timeline" in question or "when" in question or "deadline" in question:
        incomplete_tasks = [item for item in all_items if item.status != "Done"]
        
        if not incomplete_tasks:
            answer = "All tasks are complete! No pending ETAs."
        else:
            total_eta = sum(calculate_eta(item) for item in incomplete_tasks)
            avg_eta = total_eta / len(incomplete_tasks)
            
            # Find longest ETA task
            longest_task = max(incomplete_tasks, key=lambda x: calculate_eta(x))
            longest_eta = calculate_eta(longest_task)
            
            answer = f"Total estimated time: {total_eta:.1f} days across {len(incomplete_tasks)} tasks. "
            answer += f"Average ETA: {avg_eta:.1f}d. "
            answer += f"Critical path: {longest_task.jiraKey} ({longest_eta:.1f}d)."
    
    # Question: Status summary
    elif "status" in question or "overview" in question or "summary" in question:
        status_counts = {}
        for item in all_items:
            status = item.status
            status_counts[status] = status_counts.get(status, 0) + 1
        
        status_summary = ", ".join([f"{count} {status}" for status, count in sorted(status_counts.items())])
        avg_completion = sum(item.percent for item in all_items) / len(all_items) if all_items else 0
        
        answer = f"Task status: {status_summary}. Overall completion: {avg_completion:.0f}%."
    
    # Question: Documentation status
    elif "doc" in question or "documentation" in question:
        docs_incomplete = []
        for item in all_items:
            for subtask in item.subtasks:
                if not subtask.get("done") and "doc" in subtask.get("label", "").lower():
                    docs_incomplete.append(item)
                    break
        
        if not docs_incomplete:
            answer = "Documentation is up to date across all tasks! 📚✅"
        else:
            answer = f"{len(docs_incomplete)} task{'s have' if len(docs_incomplete) > 1 else ' has'} incomplete documentation: "
            answer += ", ".join([item.jiraKey for item in docs_incomplete[:5]])
            if len(docs_incomplete) > 5:
                answer += f" (and {len(docs_incomplete) - 5} more)"
    
    # Default: General insights
    else:
        velocity = calculate_velocity(all_items)
        done = sum(1 for item in all_items if item.status == "Done")
        total = len(all_items)
        avg_completion = sum(item.percent for item in all_items) / total if total > 0 else 0
        
        answer = f"Sprint overview: {done}/{total} tasks done ({avg_completion:.0f}% avg), velocity {velocity} commits/week. "
        
        high_priority_incomplete = sum(1 for item in all_items if item.priority == "High" and item.status != "Done")
        if high_priority_incomplete > 0:
            answer += f"⚠️ {high_priority_incomplete} high-priority task{'s' if high_priority_incomplete > 1 else ''} in progress."
        else:
            answer += "All priorities under control."
    
    return {"answer": answer}

@app.post("/approve/merge/{jira_key}")
def approve_merge(jira_key: str):
    item = store.get(jira_key)
    if not item:
        raise HTTPException(404, "Not found")
    now = datetime.utcnow().isoformat() + "Z"
    item.status = "Done"
    item.percent = 100
    item.updatedAt = now
    item.traces.append({"step": "human_approval", "detail": "Owner approved; PR merge simulated", "ts": now})
    store.upsert(item)

    # Optional integrations
    try:
        slack.post_progress_card(item.dict())
    except Exception:
        pass
    try:
        jira.transition_issue(item.jiraKey, target_state="Done")
        jira.add_comment(item.jiraKey, f"Approved via BranchMind at {now}")
    except Exception:
        pass

    return {"ok": True}

@app.post("/tasks/{jira_key}/repo")
def update_repo_metadata(jira_key: str, repo: RepoMetadata):
    """
    Update repository metadata for a task.
    Example payload:
    {
      "url": "https://gitlab.com/org/repo",
      "readmeSummary": {
        "description": "Short summary...",
        "techStack": ["Python", "FastAPI", "Postgres"],
        "contributors": ["alice", "bob", "carol"]
      }
    }
    """
    item = store.get(jira_key)
    if not item:
        raise HTTPException(404, f"Task {jira_key} not found")
    
    item.repo = repo
    now = datetime.utcnow().isoformat() + "Z"
    item.updatedAt = now
    item.traces.append({
        "step": "repo_metadata_updated",
        "detail": f"Repository linked: {repo.url}",
        "ts": now
    })
    store.upsert(item)
    
    return {"ok": True, "jiraKey": jira_key, "repo": repo.dict()}

@app.post("/jira/sync")
def sync_jira(jql: str = "project=ABC ORDER BY updated DESC", max_results: int = 50):
    """
    Sync JIRA issues using JQL query.
    
    Query parameters:
        jql: JIRA Query Language string (default: "project=ABC ORDER BY updated DESC")
        max_results: Maximum number of issues to sync (default: 50)
    
    Example:
        POST /jira/sync?jql=project=ABC ORDER BY updated DESC&max_results=20
    
    Returns:
        {"ok": true, "count": 12, "synced": ["ABC-1", "ABC-2", ...]}
    """
    try:
        # Fetch issues from JIRA using JQL
        issues = jira.search_issues(jql, max_results)
        
        synced_keys = []
        now = datetime.utcnow().isoformat() + "Z"
        
        for issue in issues:
            jira_key = issue.get("key")
            if not jira_key:
                continue
                
            # Check if item already exists
            existing = store.get(jira_key)
            
            if existing:
                # Update existing item
                existing.title = issue.get("summary", existing.title)
                existing.status = issue.get("status", existing.status)
                existing.updatedAt = now
                existing.traces.append({
                    "step": "jira_sync",
                    "detail": f"Synced from JIRA via JQL query",
                    "ts": now
                })
                store.upsert(existing)
            else:
                # Create new item from JIRA data
                new_item = ProgressItem(
                    jiraKey=jira_key,
                    title=issue.get("summary", jira_key),
                    branch=f"{jira_key.lower()}-feature",
                    status=issue.get("status", "To Do"),
                    percent=0,
                    updatedAt=now,
                    subtasks=[],
                    lastCommit=None,
                    traces=[{
                        "step": "jira_sync",
                        "detail": f"Created from JIRA sync (JQL: {jql[:50]}...)",
                        "ts": now
                    }]
                )
                store.upsert(new_item)
            
            synced_keys.append(jira_key)
        
        return {
            "ok": True,
            "count": len(synced_keys),
            "synced": synced_keys,
            "jql": jql
        }
        
    except Exception as e:
        raise HTTPException(500, f"JIRA sync failed: {str(e)}")

@app.post("/webhooks/git")
async def webhooks_git(request: Request, x_hub_signature_256: Optional[str] = Header(default=None)):
    payload = await request.json()

    # (Optional) verify signature if WEBHOOK_SECRET provided — omitted for brevity in hackathon demo.
    # You can add HMAC SHA256 verification here.

    branch, commit, message = parse_branch_from_webhook(payload)
    if not branch:
        return {"ok": True, "skipped": True}

    jira_key = Jira.parse_key_from_branch(branch)
    if not jira_key:
        return {"ok": True, "skipped": True}

    item = store.get(jira_key)
    now = datetime.utcnow().isoformat() + "Z"
    if not item:
        # Create a blank item if JIRA fetch fails (demo mode)
        item = ProgressItem(jiraKey=jira_key, title=jira_key, branch=branch, status="In Progress", percent=10, updatedAt=now, subtasks=[], lastCommit=None, traces=[])

    # --- Multi-Agent Intelligence Processing ---
    # GitAgent analyzes commit
    commit_data = {
        "sha": commit or "",
        "message": message or "",
        "branch": branch,
        "timestamp": now
    }
    git_analysis = agent_coordinator.git_agent.analyze_commit(commit_data)
    
    # --- Heuristic analysis (frugal) ---
    item.updatedAt = now
    item.status = "In Progress"
    if item.lastCommit:
        # bump percent slightly on each new commit up to 90
        item.percent = min(90, max(item.percent, item.percent + 10))
    else:
        item.percent = max(item.percent, 20)

    item.lastCommit = {"sha": commit or "", "message": message or "", "author": "", "time": now}
    item.traces.append({"step": "webhook_received", "detail": f"Git push on {branch}", "ts": now})
    item.traces.append({"step": "git_agent", "detail": f"Analyzed commit: {git_analysis['quality']}", "ts": now})

    store.upsert(item)
    
    # 🎬 BROADCAST LIVE SSE EVENTS FOR DEMO!
    # This makes the dashboard update in real-time without refresh
    await event_broadcaster.broadcast("task_updated", {
        "jiraKey": jira_key,
        "percent": item.percent,
        "status": item.status,
        "message": message
    })
    
    await event_broadcaster.broadcast("agent_action", {
        "agent": "GitAgent",
        "action": f"Analyzed commit {commit[:7]}",
        "detail": f"Quality: {git_analysis['quality']}, Velocity: {git_analysis['velocity']['commits_per_week']} commits/week"
    })
    
    # Trigger insight generation
    await event_broadcaster.broadcast("insight_generated", {
        "insight": f"🚀 New commit on {branch}. Sprint velocity trending upward.",
        "timestamp": now
    })

    # Optional: push to Slack
    try:
        slack.post_progress_card(item.dict())
    except Exception:
        pass

    # Optional: sync to JIRA
    try:
        jira.transition_issue(jira_key, target_state="In Progress")
    except Exception:
        pass

    return {"ok": True, "jiraKey": jira_key, "percent": item.percent, "live_broadcast": True}

@app.post("/demo/trigger-commit")
async def demo_trigger_commit():
    """
    🎬 DEMO TRIGGER - Simulate a live commit webhook for presentation
    
    This endpoint simulates a commit webhook hitting the system, showing:
    - Real-time SSE broadcasts
    - GitAgent analyzing the commit
    - Task progress updating live
    - Velocity metrics changing
    - Insights being generated
    
    Perfect for 90-second hackathon demos!
    
    Returns:
        {
            "ok": true,
            "message": "Live commit triggered!",
            "updates": [...list of SSE events broadcasted...]
        }
    """
    import random
    
    # Pick a random task to update
    all_items = store.list_all()
    if not all_items:
        raise HTTPException(404, "No tasks available for demo")
    
    # Prefer tasks that aren't done yet
    active_items = [i for i in all_items if i.status != "Done" and i.percent < 95]
    if not active_items:
        active_items = all_items
    
    item = random.choice(active_items)
    
    # Simulate commit data
    commit_messages = [
        "feat: Add dark mode support",
        "fix: Resolve blocker in authentication",
        "refactor: Improve code quality",
        "test: Add comprehensive unit tests",
        "docs: Update API documentation",
        "perf: Optimize database queries"
    ]
    
    commit_sha = f"abc{random.randint(1000, 9999)}"
    message = random.choice(commit_messages)
    now = datetime.utcnow().isoformat() + "Z"
    
    # Update task progress
    old_percent = item.percent
    item.percent = min(95, item.percent + random.randint(5, 15))
    item.updatedAt = now
    item.status = "In Progress" if item.percent < 90 else "In Review"
    item.lastCommit = {
        "sha": commit_sha,
        "message": message,
        "author": item.assignee or "demo-dev",
        "time": now
    }
    item.traces.append({
        "step": "demo_commit",
        "detail": f"Simulated commit: {message}",
        "ts": now
    })
    
    store.upsert(item)
    
    # Broadcast SSE events (these will appear live in the dashboard!)
    events_broadcasted = []
    
    # Event 1: Task updated
    await event_broadcaster.broadcast("task_updated", {
        "jiraKey": item.jiraKey,
        "percent": item.percent,
        "oldPercent": old_percent,
        "status": item.status,
        "message": message
    })
    events_broadcasted.append(f"task_updated: {item.jiraKey} → {item.percent}%")
    
    # Event 2: GitAgent action
    await event_broadcaster.broadcast("agent_action", {
        "agent": "🔀 GitAgent",
        "action": f"Analyzed commit {commit_sha[:7]}",
        "detail": f"{message}. Quality: excellent, +{item.percent - old_percent}% progress"
    })
    events_broadcasted.append(f"agent_action: GitAgent analyzed {commit_sha[:7]}")
    
    # Event 3: JiraAgent action
    await event_broadcaster.broadcast("agent_action", {
        "agent": "📋 JiraAgent",
        "action": f"Updated {item.jiraKey} to {item.percent}%",
        "detail": f"Auto-synced from commit. Status: {item.status}"
    })
    events_broadcasted.append(f"agent_action: JiraAgent updated {item.jiraKey}")
    
    # Event 4: Insight generated
    if item.percent >= 80:
        insight = f"🎯 {item.jiraKey} nearing completion ({item.percent}%). Consider moving to review!"
    else:
        insight = f"🚀 Sprint velocity improving! {item.jiraKey} progressed from {old_percent}% → {item.percent}%"
    
    await event_broadcaster.broadcast("insight_generated", {
        "insight": insight,
        "timestamp": now
    })
    events_broadcasted.append(f"insight_generated: {insight}")
    
    # Event 5: Metrics changed
    await event_broadcaster.broadcast("metrics_changed", {
        "trigger": "commit_webhook",
        "affected_task": item.jiraKey,
        "new_velocity": "↑ trending upward"
    })
    events_broadcasted.append("metrics_changed: Velocity updated")
    
    return {
        "ok": True,
        "message": "✨ Live commit triggered! Watch the dashboard update in real-time.",
        "task": {
            "jiraKey": item.jiraKey,
            "title": item.title,
            "oldPercent": old_percent,
            "newPercent": item.percent,
            "commit": message
        },
        "events_broadcasted": events_broadcasted,
        "tip": "Connect to /events/stream to see these events in real-time!"
    }
