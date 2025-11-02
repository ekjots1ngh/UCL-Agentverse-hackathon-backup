"""
Demo script to test the insights generator with sample data
"""

import sys
sys.path.insert(0, '.')

from backend.schemas import ProgressItem, Estimate
from backend.services.insights_generator import generate_smart_insights
from datetime import datetime, timedelta

# Create sample tasks with different scenarios
now = datetime.utcnow()
three_days_ago = (now - timedelta(days=3)).isoformat() + "Z"
yesterday = (now - timedelta(days=1)).isoformat() + "Z"
today = now.isoformat() + "Z"

sample_tasks = [
    # 1. High priority task at risk
    ProgressItem(
        jiraKey="PROJ-101",
        title="Critical API endpoint implementation",
        branch="feature/PROJ-101-api",
        status="In Progress",
        percent=35,
        priority="High",
        assignee="alice",
        updatedAt=three_days_ago,
        estimate=Estimate(ratio=0.35, velocity=8, eta_days=5.0),
        subtasks=[],
        traces=[
            {"step": "started", "detail": "Started work", "ts": three_days_ago}
        ]
    ),
    
    # 2. Blocked task (no recent activity)
    ProgressItem(
        jiraKey="PROJ-102",
        title="Database migration",
        branch="feature/PROJ-102-db",
        status="In Progress",
        percent=20,
        priority="Medium",
        assignee="bob",
        updatedAt=three_days_ago,
        estimate=Estimate(ratio=0.20, velocity=5, eta_days=8.0),
        subtasks=[],
        traces=[
            {"step": "started", "detail": "Started work", "ts": three_days_ago}
        ]
    ),
    
    # 3. Task almost done (quick win)
    ProgressItem(
        jiraKey="PROJ-103",
        title="Update documentation",
        branch="feature/PROJ-103-docs",
        status="In Progress",
        percent=85,
        priority="Low",
        assignee="alice",
        updatedAt=today,
        estimate=Estimate(ratio=0.85, velocity=2, eta_days=0.5),
        subtasks=[],
        traces=[
            {"step": "webhook_received", "detail": "Commit pushed", "ts": yesterday},
            {"step": "webhook_received", "detail": "Commit pushed", "ts": today}
        ]
    ),
    
    # 4. In review with incomplete docs
    ProgressItem(
        jiraKey="PROJ-104",
        title="New feature implementation",
        branch="feature/PROJ-104-feature",
        status="In Review",
        percent=95,
        priority="High",
        assignee="bob",
        updatedAt=yesterday,
        estimate=Estimate(ratio=0.95, velocity=13, eta_days=0.3),
        subtasks=[
            {"label": "Write README.md", "done": False},
            {"label": "Update API docs", "done": False}
        ],
        traces=[
            {"step": "webhook_received", "detail": "Commit pushed", "ts": yesterday}
        ]
    ),
    
    # 5. Completed task
    ProgressItem(
        jiraKey="PROJ-105",
        title="Bug fix - login validation",
        branch="fix/PROJ-105-login",
        status="Done",
        percent=100,
        priority="High",
        assignee="alice",
        updatedAt=today,
        estimate=Estimate(ratio=1.0, velocity=3, eta_days=0.0),
        subtasks=[],
        traces=[
            {"step": "webhook_received", "detail": "Commit pushed", "ts": yesterday},
            {"step": "approved", "detail": "Merged to main", "ts": today}
        ]
    ),
    
    # 6. Another task for alice (workload)
    ProgressItem(
        jiraKey="PROJ-106",
        title="Refactor authentication",
        branch="feature/PROJ-106-auth",
        status="To Do",
        percent=0,
        priority="Medium",
        assignee="alice",
        updatedAt=today,
        estimate=Estimate(ratio=0.0, velocity=5, eta_days=12.0),
        subtasks=[],
        traces=[]
    ),
    
    # 7. More commits showing velocity
    ProgressItem(
        jiraKey="PROJ-107",
        title="CI/CD pipeline setup",
        branch="feature/PROJ-107-cicd",
        status="In Progress",
        percent=60,
        priority="Medium",
        assignee="bob",
        updatedAt=today,
        estimate=Estimate(ratio=0.60, velocity=8, eta_days=3.0),
        subtasks=[],
        traces=[
            {"step": "webhook_received", "detail": "Commit pushed", "ts": yesterday},
            {"step": "webhook_received", "detail": "Commit pushed", "ts": yesterday},
            {"step": "webhook_received", "detail": "Commit pushed", "ts": today},
            {"step": "webhook_received", "detail": "Commit pushed", "ts": today}
        ]
    )
]

# Generate insights
print("\n" + "="*60)
print("🤖 AI-POWERED INSIGHTS GENERATOR - DEMO")
print("="*60)
print(f"\nAnalyzing {len(sample_tasks)} tasks...\n")

insights = generate_smart_insights(sample_tasks)

print("📊 SMART INSIGHTS:\n")
for i, insight in enumerate(insights, 1):
    print(f"{i}. {insight}")

print("\n" + "="*60)
print("✨ Insights are ready for /metrics endpoint!")
print("="*60 + "\n")

# Show task summary
print("📋 Task Summary:")
print(f"  Total: {len(sample_tasks)}")
print(f"  Done: {sum(1 for t in sample_tasks if t.status == 'Done')}")
print(f"  In Progress: {sum(1 for t in sample_tasks if t.status == 'In Progress')}")
print(f"  In Review: {sum(1 for t in sample_tasks if t.status == 'In Review')}")
print(f"  To Do: {sum(1 for t in sample_tasks if t.status == 'To Do')}")
print(f"\n  High Priority: {sum(1 for t in sample_tasks if t.priority == 'High')}")
print(f"  Assignees: {len(set(t.assignee for t in sample_tasks if t.assignee))}\n")
