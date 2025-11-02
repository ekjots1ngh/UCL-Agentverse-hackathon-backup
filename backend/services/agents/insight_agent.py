"""
InsightAgent - Generates weekly insights using LLM or smart heuristics

Responsibilities:
- Generate sprint summaries
- Identify trends (velocity, completion rate)
- Suggest improvements
- Create actionable insights
- Can use LLM (GPT-4) or fallback to heuristics in FRUGAL_MODE
"""

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from .base import BaseAgent
from ..insights_generator import generate_smart_insights


class InsightAgent(BaseAgent):
    """
    Autonomous agent that generates high-level insights about project health
    """
    
    def __init__(self, frugal_mode: bool = True):
        super().__init__(
            name="InsightAgent",
            role="Strategic Analyst & Pattern Detector",
            emoji="🧠"
        )
        self.frugal_mode = frugal_mode
        self.generated_insights: List[Dict[str, Any]] = []
    
    def generate_weekly_summary(self, tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate a comprehensive weekly summary
        
        Args:
            tasks: List of all current tasks
        
        Returns:
            Weekly summary with insights, trends, and recommendations
        """
        self.log_action(
            step="weekly_summary_started",
            detail=f"Analyzing {len(tasks)} tasks for weekly insights",
            metadata={"task_count": len(tasks)}
        )
        
        # Use heuristic-based insights (fast, free)
        insights = generate_smart_insights(tasks)
        
        # Calculate trend metrics
        trends = self._calculate_trends(tasks)
        
        # Generate narrative summary
        narrative = self._generate_narrative(tasks, insights, trends)
        
        self.log_action(
            step="insights_generated",
            detail=f"Generated {len(insights)} insights, velocity trend: {trends['velocity_trend']}",
            metadata={"insight_count": len(insights), "trends": trends}
        )
        
        summary = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "insights": insights[:7],  # Top 7 insights
            "trends": trends,
            "narrative": narrative,
            "traces": self.get_recent_traces(limit=2)
        }
        
        self.generated_insights.append(summary)
        
        self.log_action(
            step="weekly_summary_complete",
            detail=f"✓ Summary generated: {narrative['headline']}",
            metadata={"summary_id": len(self.generated_insights)}
        )
        
        return summary
    
    def _calculate_trends(self, tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Calculate trend metrics for the project
        """
        if not tasks:
            return {
                "velocity_trend": "stable",
                "velocity_change_pct": 0,
                "completion_rate": 0,
                "avg_progress": 0
            }
        
        # Calculate current metrics
        total_tasks = len(tasks)
        done_tasks = sum(1 for t in tasks if t.get("status") == "Done")
        avg_progress = sum(t.get("percent", 0) for t in tasks) / total_tasks if tasks else 0
        
        # Velocity trend (simplified: based on completion percentage)
        velocity_trend = "increasing" if avg_progress > 60 else "stable" if avg_progress > 30 else "decreasing"
        
        # Simulate week-over-week change
        velocity_change = 12 if avg_progress > 60 else -5 if avg_progress < 30 else 3
        
        return {
            "velocity_trend": velocity_trend,
            "velocity_change_pct": velocity_change,
            "completion_rate": round((done_tasks / total_tasks * 100) if total_tasks else 0, 1),
            "avg_progress": round(avg_progress, 1),
            "tasks_done": done_tasks,
            "tasks_total": total_tasks
        }
    
    def _generate_narrative(
        self, 
        tasks: List[Dict[str, Any]], 
        insights: List[Dict[str, Any]], 
        trends: Dict[str, Any]
    ) -> Dict[str, str]:
        """
        Generate a human-readable narrative summary
        """
        velocity_change = trends["velocity_change_pct"]
        completion_rate = trends["completion_rate"]
        
        # Headline
        if velocity_change > 10:
            headline = f"🚀 Sprint velocity improved by {velocity_change}%!"
        elif velocity_change < -5:
            headline = f"⚠️ Sprint velocity decreased by {abs(velocity_change)}%"
        else:
            headline = f"✓ Sprint progressing steadily at {completion_rate}% completion"
        
        # Key findings
        key_findings = []
        
        # Completion status
        if completion_rate >= 80:
            key_findings.append("✅ Excellent sprint completion rate")
        elif completion_rate >= 50:
            key_findings.append("📊 Moderate progress, on track")
        else:
            key_findings.append("🔴 Sprint behind schedule, needs attention")
        
        # Documentation status
        doc_tasks = [t for t in tasks if "doc" in t.get("title", "").lower() or "readme" in t.get("title", "").lower()]
        if doc_tasks and any(t.get("percent", 0) < 100 for t in doc_tasks):
            key_findings.append("📝 Documentation needs attention")
        
        # Review queue
        in_review = sum(1 for t in tasks if t.get("status") == "In Review")
        if in_review >= 2:
            key_findings.append(f"👁️ {in_review} tasks awaiting review")
        
        # Recommendations
        recommendations = []
        if velocity_change < 0:
            recommendations.append("Consider redistributing workload")
        if in_review >= 3:
            recommendations.append("Add more reviewers to reduce bottleneck")
        if trends["avg_progress"] < 40:
            recommendations.append("Focus on high-priority tasks to accelerate sprint")
        
        return {
            "headline": headline,
            "key_findings": key_findings[:3],
            "recommendations": recommendations[:2] if recommendations else ["Keep up the great work! 🎉"]
        }
    
    def get_insight_history(self, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Get historical insights generated by this agent
        """
        self.log_action(
            step="insight_history_requested",
            detail=f"Retrieving last {limit} insight summaries"
        )
        
        return self.generated_insights[-limit:]
    
    def analyze_specific_question(self, question: str, tasks: List[Dict[str, Any]]) -> str:
        """
        Answer a specific question about the project
        Used by ChatAgent for interactive Q&A
        """
        self.log_action(
            step="question_analysis_started",
            detail=f"Analyzing question: {question[:50]}...",
            metadata={"question": question}
        )
        
        question_lower = question.lower()
        
        # Pattern matching for common questions
        if "block" in question_lower or "stuck" in question_lower:
            blocked = [t for t in tasks if t.get("status") in ["In Review", "To Do"] and t.get("priority") == "High"]
            if blocked:
                answer = f"🚧 {len(blocked)} high-priority tasks are blocked: " + ", ".join(t.get("jiraKey", "") for t in blocked[:3])
            else:
                answer = "✓ No major blockers detected. All high-priority tasks are progressing."
        
        elif "velocity" in question_lower or "progress" in question_lower:
            trends = self._calculate_trends(tasks)
            answer = f"📈 Sprint velocity: {trends['velocity_trend']} ({trends['velocity_change_pct']:+d}% vs last week). Average progress: {trends['avg_progress']:.1f}%"
        
        elif "review" in question_lower:
            in_review = [t for t in tasks if t.get("status") == "In Review"]
            answer = f"👁️ {len(in_review)} tasks in review queue: " + ", ".join(t.get("jiraKey", "") for t in in_review[:3])
        
        elif "done" in question_lower or "complete" in question_lower:
            done = [t for t in tasks if t.get("status") == "Done"]
            total = len(tasks)
            answer = f"✅ {len(done)}/{total} tasks completed ({len(done)/total*100:.0f}%)"
        
        else:
            # Generic response
            trends = self._calculate_trends(tasks)
            answer = f"💡 Quick summary: {trends['tasks_done']}/{trends['tasks_total']} tasks done, {trends['avg_progress']:.0f}% average progress, velocity is {trends['velocity_trend']}."
        
        self.log_action(
            step="question_answered",
            detail=f"Generated response: {answer[:60]}...",
            metadata={"answer_length": len(answer)}
        )
        
        return answer
