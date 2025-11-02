"""
Compelling Demo Data - AgentVerse Story
A narrative about building an AI-powered coding assistant for hackathons
"""

from datetime import datetime
from backend.schemas import ProgressItem, Estimate, RepoMetadata, RepoReadmeSummary


def seed_agentverse_story(store):
    """
    Seed store with a compelling narrative: Team building 'AgentVerse'
    - An AI-powered multi-agent system for autonomous software development
    - Perfect for showcasing the dashboard's capabilities
    - Realistic progress states and intelligent insights
    """
    now = datetime.utcnow().isoformat() + "Z"
    
    # ✅ COMPLETED: Multi-agent orchestration (the core!)
    store.upsert(
        ProgressItem(
            jiraKey="AGV-101",
            title="🤖 Multi-agent orchestration framework",
            branch="feature/AGV-101-orchestration",
            status="Done",
            priority="High",
            assignee="alice",
            percent=100,
            updatedAt=now,
            subtasks=[
                {"label": "Design agent communication protocol", "done": True},
                {"label": "Implement message queue", "done": True},
                {"label": "Add fault tolerance & retries", "done": True},
                {"label": "Write comprehensive tests", "done": True},
            ],
            lastCommit={
                "sha": "7f3a9b2",
                "message": "feat: complete multi-agent orchestration 🚀",
                "author": "alice@agentverse.ai",
                "time": now
            },
            estimate=Estimate(ratio=1.0, velocity=13, eta_days=0.0),
            traces=[
                {"step": "webhook_received", "detail": "Final commit merged to main", "ts": now},
                {"step": "code_agent", "detail": "All 4 checklist items verified ✓", "ts": now},
                {"step": "task_agent", "detail": "JIRA → Done (auto-closed)", "ts": now},
                {"step": "comms_agent", "detail": "🎉 Team celebration in #engineering", "ts": now},
            ],
            repo=RepoMetadata(
                url="https://github.com/agentverse/core",
                readmeSummary=RepoReadmeSummary(
                    description="AgentVerse: Multi-agent AI system for autonomous software development at hackathons",
                    techStack=["Python", "FastAPI", "React", "LangChain", "Docker", "Redis"],
                    contributors=["alice", "bob", "carol", "david"]
                )
            )
        )
    )
    
    # 🔥 IN PROGRESS: AI Code Review Agent (high priority!)
    store.upsert(
        ProgressItem(
            jiraKey="AGV-102",
            title="🎯 Smart code review agent with GPT-4",
            branch="feature/AGV-102-code-review",
            status="In Progress",
            priority="High",
            assignee="bob",
            percent=73,
            updatedAt=now,
            subtasks=[
                {"label": "Integrate OpenAI API with streaming", "done": True},
                {"label": "Parse git diffs with AST analysis", "done": True},
                {"label": "Generate actionable feedback", "done": True},
                {"label": "Security vulnerability scanning", "done": False},
                {"label": "Performance optimization tips", "done": False},
            ],
            lastCommit={
                "sha": "c4d2e1f",
                "message": "feat: add intelligent diff parser with AST",
                "author": "bob@agentverse.ai",
                "time": now
            },
            estimate=Estimate(ratio=0.73, velocity=8, eta_days=1.8),
            traces=[
                {"step": "webhook_received", "detail": "3 commits pushed in last hour 🔥", "ts": now},
                {"step": "code_agent", "detail": "60% of acceptance criteria met", "ts": now},
                {"step": "task_agent", "detail": "Progress updated: 73% complete", "ts": now},
                {"step": "coordinator", "detail": "On track for sprint deadline ✓", "ts": now},
            ],
        )
    )
    
    # 📋 IN REVIEW: Dashboard (almost ready for demo!)
    store.upsert(
        ProgressItem(
            jiraKey="AGV-103",
            title="📊 Real-time dashboard with AI insights",
            branch="feature/AGV-103-dashboard",
            status="In Review",
            priority="High",
            assignee="carol",
            percent=95,
            updatedAt=now,
            subtasks=[
                {"label": "React dashboard with dark mode", "done": True},
                {"label": "Recharts integration (velocity/pie)", "done": True},
                {"label": "AI insights generator (10 heuristics)", "done": True},
                {"label": "Responsive mobile design", "done": True},
                {"label": "Documentation + demo screenshots", "done": False},
            ],
            lastCommit={
                "sha": "9a8b7c6",
                "message": "docs: add dashboard screenshots to README",
                "author": "carol@agentverse.ai",
                "time": now
            },
            estimate=Estimate(ratio=0.95, velocity=5, eta_days=0.2),
            traces=[
                {"step": "webhook_received", "detail": "Documentation commit detected 📝", "ts": now},
                {"step": "code_agent", "detail": "4/5 checklist items complete", "ts": now},
                {"step": "task_agent", "detail": "JIRA → In Review", "ts": now},
                {"step": "coordinator", "detail": "🎨 Ready for demo! Awaiting approval", "ts": now},
            ],
        )
    )
    
    # ⚡ IN PROGRESS: Auth system (medium priority)
    store.upsert(
        ProgressItem(
            jiraKey="AGV-104",
            title="🔐 Authentication & user management",
            branch="feature/AGV-104-auth",
            status="In Progress",
            priority="Medium",
            assignee="david",
            percent=45,
            updatedAt=now,
            subtasks=[
                {"label": "JWT token generation & validation", "done": True},
                {"label": "Password hashing with bcrypt", "done": True},
                {"label": "OAuth2 providers (GitHub, Google)", "done": False},
                {"label": "Session management & refresh tokens", "done": False},
                {"label": "Rate limiting middleware", "done": False},
            ],
            lastCommit={
                "sha": "e3f2d1c",
                "message": "feat: add JWT refresh token rotation",
                "author": "david@agentverse.ai",
                "time": now
            },
            estimate=Estimate(ratio=0.45, velocity=8, eta_days=3.5),
            traces=[
                {"step": "webhook_received", "detail": "2 commits in last 6 hours", "ts": now},
                {"step": "code_agent", "detail": "Basic auth flow implemented ✓", "ts": now},
                {"step": "task_agent", "detail": "Steady progress, 45% complete", "ts": now},
            ],
        )
    )
    
    # 📦 TO DO: Docker deployment
    store.upsert(
        ProgressItem(
            jiraKey="AGV-105",
            title="🚀 Docker deployment & CI/CD pipeline",
            branch="feature/AGV-105-docker",
            status="To Do",
            priority="Medium",
            assignee="alice",
            percent=0,
            updatedAt=now,
            subtasks=[
                {"label": "Multi-stage Dockerfile optimization", "done": False},
                {"label": "Docker Compose for local dev", "done": False},
                {"label": "GitHub Actions CI/CD workflow", "done": False},
                {"label": "Production environment secrets", "done": False},
            ],
            lastCommit=None,
            estimate=Estimate(ratio=0.0, velocity=5, eta_days=4.0),
            traces=[],
        )
    )
    
    # 🧪 TO DO: E2E Testing
    store.upsert(
        ProgressItem(
            jiraKey="AGV-106",
            title="🧪 End-to-end testing suite",
            branch="feature/AGV-106-e2e-tests",
            status="To Do",
            priority="Low",
            assignee="bob",
            percent=0,
            updatedAt=now,
            subtasks=[
                {"label": "Playwright setup & config", "done": False},
                {"label": "Critical user flow tests", "done": False},
                {"label": "Visual regression with Percy", "done": False},
                {"label": "CI integration & reporting", "done": False},
            ],
            lastCommit=None,
            estimate=Estimate(ratio=0.0, velocity=3, eta_days=5.0),
            traces=[],
        )
    )
    
    return "AgentVerse story seeded successfully! 🚀"
