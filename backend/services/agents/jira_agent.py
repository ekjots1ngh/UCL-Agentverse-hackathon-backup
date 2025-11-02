"""
JiraAgent - Syncs issues, detects blockers, monitors review queues

Responsibilities:
- Sync JIRA issues and update task status
- Detect blockers (tasks stuck in same status >3 days)
- Monitor review queue bottlenecks
- Alert on high-priority risks
- Track story point completion
"""

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from .base import BaseAgent


class JiraAgent(BaseAgent):
    """
    Autonomous agent that monitors JIRA and detects project blockers
    """
    
    def __init__(self):
        super().__init__(
            name="JiraAgent",
            role="Issue Tracker & Blocker Detective",
            emoji="📋"
        )
        self.task_state_history: Dict[str, List[Dict]] = {}
    
    def sync_task(self, task_key: str, new_status: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Sync a JIRA task and detect any blockers or anomalies
        
        Args:
            task_key: JIRA key like "AGV-102"
            new_status: New status like "In Progress", "In Review", "Done"
            task_data: Full task data including priority, assignee, etc.
        
        Returns:
            Sync results with detected issues and recommendations
        """
        self.log_action(
            step="jira_sync_started",
            detail=f"Syncing {task_key} → {new_status}",
            metadata={"task": task_key, "status": new_status}
        )
        
        # Track state history
        if task_key not in self.task_state_history:
            self.task_state_history[task_key] = []
        
        self.task_state_history[task_key].append({
            "status": new_status,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "data": task_data
        })
        
        # Detect blockers
        blockers = self._detect_blockers(task_key, task_data)
        
        # Check review queue
        review_queue_status = self._check_review_queue(task_key, new_status)
        
        # Assess priority risks
        priority_risks = self._assess_priority_risks(task_data)
        
        # Log findings
        if blockers:
            self.log_action(
                step="blocker_detected",
                detail=f"⚠️ {task_key}: {blockers[0]['reason']}",
                metadata={"blockers": blockers}
            )
        
        if new_status == "In Review":
            self.log_action(
                step="review_queue_updated",
                detail=f"{task_key} moved to review queue",
                metadata={"queue_status": review_queue_status}
            )
        
        self.log_action(
            step="jira_sync_complete",
            detail=f"✓ {task_key} synced successfully",
            metadata={"status": new_status, "issues_found": len(blockers)}
        )
        
        return {
            "task_key": task_key,
            "new_status": new_status,
            "blockers": blockers,
            "review_queue_status": review_queue_status,
            "priority_risks": priority_risks,
            "traces": self.get_recent_traces(limit=3)
        }
    
    def _detect_blockers(self, task_key: str, task_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Detect if a task is blocked
        
        Blockers:
        - No progress in >3 days
        - High priority but low completion (<30%)
        - Stuck in review >5 days
        """
        blockers = []
        
        # Check progress stagnation
        history = self.task_state_history.get(task_key, [])
        if len(history) >= 2:
            last_update = datetime.fromisoformat(history[-1]["timestamp"].replace("Z", ""))
            days_since_update = (datetime.utcnow() - last_update).days
            
            if days_since_update >= 3 and task_data.get("status") != "Done":
                blockers.append({
                    "type": "stagnant",
                    "reason": f"No updates in {days_since_update} days",
                    "severity": "high" if days_since_update >= 5 else "medium"
                })
        
        # Check high priority risks
        if task_data.get("priority") == "High" and task_data.get("percent", 0) < 30:
            blockers.append({
                "type": "priority_risk",
                "reason": f"High priority task only {task_data.get('percent', 0)}% complete",
                "severity": "high"
            })
        
        # Check review queue bottleneck
        if task_data.get("status") == "In Review":
            if history:
                review_entry = next((h for h in reversed(history) if h["status"] == "In Review"), None)
                if review_entry:
                    review_start = datetime.fromisoformat(review_entry["timestamp"].replace("Z", ""))
                    days_in_review = (datetime.utcnow() - review_start).days
                    
                    if days_in_review >= 3:
                        blockers.append({
                            "type": "review_bottleneck",
                            "reason": f"In review for {days_in_review} days",
                            "severity": "medium"
                        })
        
        return blockers
    
    def _check_review_queue(self, task_key: str, status: str) -> Dict[str, Any]:
        """
        Check review queue status across all tasks
        """
        # Count tasks in review
        in_review_count = sum(
            1 for history in self.task_state_history.values()
            if history and history[-1]["status"] == "In Review"
        )
        
        return {
            "total_in_review": in_review_count,
            "bottleneck": in_review_count >= 3,  # More than 3 tasks in review
            "recommendation": "Consider adding reviewers" if in_review_count >= 3 else "Queue healthy"
        }
    
    def _assess_priority_risks(self, task_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Assess risks based on priority and completion
        """
        risks = []
        
        priority = task_data.get("priority", "Low")
        percent = task_data.get("percent", 0)
        
        if priority == "High" and percent < 50:
            risks.append({
                "type": "high_priority_behind",
                "message": f"High priority task at {percent}% - needs attention",
                "urgency": "high"
            })
        
        if priority == "High" and task_data.get("status") == "To Do":
            risks.append({
                "type": "high_priority_not_started",
                "message": "High priority task not started yet",
                "urgency": "critical"
            })
        
        return risks
    
    def get_blocker_summary(self) -> Dict[str, Any]:
        """
        Get summary of all blockers across all tasks
        """
        self.log_action(
            step="blocker_summary_requested",
            detail="Generating blocker summary for all tasks"
        )
        
        all_blockers = []
        for task_key, history in self.task_state_history.items():
            if history:
                last_state = history[-1]
                # Simplified blocker check
                if last_state["data"].get("status") == "In Review":
                    all_blockers.append({
                        "task": task_key,
                        "type": "in_review",
                        "message": f"{task_key} waiting for review"
                    })
        
        return {
            "total_blockers": len(all_blockers),
            "blockers": all_blockers[:5],  # Top 5
            "health_score": max(0, 100 - (len(all_blockers) * 10))  # 0-100
        }
