"""
GitAgent - Watches repositories, analyzes commits, tracks velocity

Responsibilities:
- Parse git diffs and commit messages
- Extract checklist items from commit messages
- Calculate code velocity (commits per day/week)
- Detect patterns (commit frequency, file changes)
- Update task context with code insights
"""

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from .base import BaseAgent


class GitAgent(BaseAgent):
    """
    Autonomous agent that monitors Git repositories
    """
    
    def __init__(self):
        super().__init__(
            name="GitAgent",
            role="Repository Monitor & Code Analyzer",
            emoji="🔀"
        )
        self.commit_history: List[Dict[str, Any]] = []
    
    def analyze_commit(self, commit_data: Dict[str, Any], task_key: str) -> Dict[str, Any]:
        """
        Analyze a git commit and extract actionable insights
        
        Args:
            commit_data: Dict with sha, message, author, timestamp
            task_key: JIRA key like "AGV-102"
        
        Returns:
            Analysis results with matched checklists, velocity metrics
        """
        self.log_action(
            step="commit_received",
            detail=f"Analyzing commit {commit_data.get('sha', 'unknown')[:7]} for {task_key}",
            metadata={"task": task_key, "sha": commit_data.get('sha')}
        )
        
        # Parse commit message for checklist items
        message = commit_data.get('message', '').lower()
        matched_items = self._extract_checklist_items(message)
        
        # Calculate velocity
        self.commit_history.append({
            **commit_data,
            "task_key": task_key,
            "analyzed_at": datetime.utcnow().isoformat() + "Z"
        })
        velocity = self._calculate_velocity()
        
        # Log findings
        if matched_items:
            self.log_action(
                step="checklist_matched",
                detail=f"Matched {len(matched_items)} checklist items: {', '.join(matched_items[:2])}...",
                metadata={"items": matched_items, "task": task_key}
            )
        
        self.log_action(
            step="velocity_calculated",
            detail=f"Current velocity: {velocity['commits_per_day']:.1f} commits/day",
            metadata={"velocity": velocity}
        )
        
        return {
            "matched_checklist_items": matched_items,
            "velocity": velocity,
            "commit_quality": self._assess_commit_quality(message),
            "traces": self.get_recent_traces(limit=3)
        }
    
    def _extract_checklist_items(self, commit_message: str) -> List[str]:
        """
        Extract checklist items from commit message
        
        Patterns:
        - "feat: add login form" → matches "implement form"
        - "fix: validation errors" → matches "add validation"
        - "docs: update README" → matches "write documentation"
        """
        keywords = {
            "form": ["implement form", "ui form"],
            "validation": ["add validation", "error handling"],
            "test": ["write tests", "basic tests", "unit tests"],
            "docs": ["documentation", "write docs", "readme"],
            "api": ["endpoint", "api integration"],
            "auth": ["authentication", "login", "jwt"],
            "middleware": ["middleware", "session"],
            "database": ["db", "database", "schema"],
        }
        
        matched = []
        for keyword, checklist_phrases in keywords.items():
            if keyword in commit_message:
                matched.extend(checklist_phrases)
        
        return list(set(matched))[:4]  # Max 4 items
    
    def _calculate_velocity(self) -> Dict[str, float]:
        """Calculate commit velocity metrics"""
        if not self.commit_history:
            return {"commits_per_day": 0.0, "commits_per_week": 0.0}
        
        # Last 7 days
        now = datetime.utcnow()
        week_ago = now - timedelta(days=7)
        
        recent_commits = [
            c for c in self.commit_history[-50:]  # Last 50 commits
        ]
        
        commits_this_week = len(recent_commits)
        
        return {
            "commits_per_day": commits_this_week / 7.0,
            "commits_per_week": float(commits_this_week),
            "total_commits": len(self.commit_history)
        }
    
    def _assess_commit_quality(self, message: str) -> str:
        """
        Assess commit message quality
        
        Returns: "excellent", "good", "needs_improvement"
        """
        # Conventional commit prefixes
        has_prefix = any(message.startswith(p) for p in ["feat:", "fix:", "docs:", "refactor:", "test:", "chore:"])
        has_description = len(message) > 20
        
        if has_prefix and has_description:
            return "excellent"
        elif has_prefix or has_description:
            return "good"
        else:
            return "needs_improvement"
    
    def get_velocity_trend(self) -> Dict[str, Any]:
        """
        Get velocity trend for dashboard charts
        """
        self.log_action(
            step="velocity_trend_requested",
            detail="Generating velocity trend for last 7 days"
        )
        
        # Group commits by day
        now = datetime.utcnow()
        daily_counts = {}
        
        for i in range(7):
            date = (now - timedelta(days=6-i)).strftime("%Y-%m-%d")
            daily_counts[date] = 0
        
        # Count commits per day
        for commit in self.commit_history[-50:]:
            # Simplified: just increment recent days
            date = list(daily_counts.keys())[-1]
            daily_counts[date] += 1
        
        return {
            "dates": list(daily_counts.keys()),
            "commits": list(daily_counts.values()),
            "trend": "increasing" if sum(list(daily_counts.values())[-3:]) > sum(list(daily_counts.values())[:3]) else "stable"
        }
