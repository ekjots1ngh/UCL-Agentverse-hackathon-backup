"""
Insights Generator - AI-Powered Heuristics
Generates smart, actionable insights from task data using rule-based heuristics.
"""

from datetime import datetime, timedelta
from typing import List, Dict, Any


class InsightsGenerator:
    """Generate AI-powered insights from task data using smart heuristics"""
    
    @staticmethod
    def generate_insights(items: List[Any]) -> List[str]:
        """
        Generate a list of actionable insights based on task state.
        
        Args:
            items: List of ProgressItem objects
        
        Returns prioritized insights (most important first).
        """
        insights = []
        
        if not items:
            return ["No tasks found. Start by syncing JIRA or adding tasks manually."]
        
        # Calculate basic metrics
        total = len(items)
        done = sum(1 for item in items if item.status == "Done")
        in_progress = sum(1 for item in items if item.status == "In Progress")
        in_review = sum(1 for item in items if item.status == "In Review")
        todo = sum(1 for item in items if item.status == "To Do")
        
        # 1. CRITICAL: Blocked tasks (highest priority)
        blocked_tasks = InsightsGenerator._detect_blocked_tasks(items)
        if blocked_tasks:
            insights.append(f"🚨 {len(blocked_tasks)} task{'s' if len(blocked_tasks) != 1 else ''} appear blocked (no progress >3 days)")
        
        # 2. CRITICAL: High priority tasks at risk
        high_priority_at_risk = [
            item for item in items 
            if item.priority == "High" 
            and item.status != "Done" 
            and item.percent < 50
        ]
        if high_priority_at_risk:
            insights.append(f"⚠️  {len(high_priority_at_risk)} high-priority task{'s' if len(high_priority_at_risk) != 1 else ''} under 50% complete")
        
        # 3. Review queue piling up
        if in_review > total * 0.3:  # More than 30% in review
            insights.append(f"📋 Review queue is heavy ({in_review} tasks) - consider pairing reviewers")
        
        # 4. Velocity insights
        velocity_insight = InsightsGenerator._analyze_velocity(items)
        if velocity_insight:
            insights.append(velocity_insight)
        
        # 5. Workload distribution
        workload_insight = InsightsGenerator._analyze_workload(items)
        if workload_insight:
            insights.append(workload_insight)
        
        # 6. Sprint progress (positive)
        completion_rate = (done / total * 100) if total > 0 else 0
        if completion_rate >= 80:
            insights.append(f"🎯 Excellent progress! {completion_rate:.0f}% of tasks completed")
        elif completion_rate >= 50:
            insights.append(f"📈 On track: {completion_rate:.0f}% completion rate")
        elif completion_rate < 30 and total > 2:
            insights.append(f"🐌 Sprint moving slowly ({completion_rate:.0f}% done) - check for blockers")
        
        # 7. Documentation debt
        doc_insight = InsightsGenerator._check_documentation_debt(items)
        if doc_insight:
            insights.append(doc_insight)
        
        # 8. Estimate accuracy (if estimates exist)
        estimate_insight = InsightsGenerator._analyze_estimates(items)
        if estimate_insight:
            insights.append(estimate_insight)
        
        # 9. Quick wins available
        quick_wins = [
            item for item in items 
            if item.status == "In Progress" 
            and item.percent >= 80
        ]
        if quick_wins:
            insights.append(f"🎁 {len(quick_wins)} task{'s' if len(quick_wins) != 1 else ''} at 80%+ - push to completion!")
        
        # 10. No activity warning
        if in_progress == 0 and todo > 0:
            insights.append(f"💤 No tasks in progress - {todo} task{'s' if todo != 1 else ''} waiting to start")
        
        # Return top 5-7 most important insights
        return insights[:7] if insights else ["All tasks looking good! Keep up the momentum."]
    
    @staticmethod
    def _detect_blocked_tasks(items: List[Any]) -> List[Any]:
        """Detect tasks that appear blocked (no recent progress)"""
        blocked = []
        now = datetime.utcnow()
        three_days_ago = now - timedelta(days=3)
        
        for item in items:
            if item.status in ["To Do", "Done"]:
                continue  # Skip - not active or already done
            
            # Check if there's any recent trace activity
            has_recent_activity = False
            for trace in item.traces:
                try:
                    # Parse timestamp (handle ISO format)
                    ts_str = trace.get("ts", "")
                    if "T" in ts_str:
                        ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
                        if ts >= three_days_ago:
                            has_recent_activity = True
                            break
                except:
                    pass
            
            # Also check if task is stuck at low completion
            if not has_recent_activity and item.percent < 30:
                blocked.append(item)
        
        return blocked
    
    @staticmethod
    def _analyze_velocity(items: List[Any]) -> str:
        """Analyze velocity trends from commits/traces"""
        now = datetime.utcnow()
        week_ago = now - timedelta(days=7)
        two_weeks_ago = now - timedelta(days=14)
        
        recent_commits = 0
        prev_commits = 0
        
        for item in items:
            for trace in item.traces:
                if trace.get("step") == "webhook_received":
                    try:
                        ts_str = trace.get("ts", "")
                        if "T" in ts_str:
                            ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
                            if ts >= week_ago:
                                recent_commits += 1
                            elif ts >= two_weeks_ago:
                                prev_commits += 1
                    except:
                        pass
        
        if prev_commits == 0:
            if recent_commits >= 5:
                return f"🚀 Strong velocity: {recent_commits} commits this week"
            return None
        
        change = ((recent_commits - prev_commits) / prev_commits * 100)
        if change >= 20:
            return f"📊 Velocity up {change:.0f}% ({recent_commits} vs {prev_commits} commits)"
        elif change <= -20:
            return f"📉 Velocity down {abs(change):.0f}% - team may need support"
        
        return None
    
    @staticmethod
    def _analyze_workload(items: List[Any]) -> str:
        """Analyze workload distribution across assignees"""
        assignee_tasks = {}
        for item in items:
            if item.assignee and item.status != "Done":
                assignee_tasks[item.assignee] = assignee_tasks.get(item.assignee, 0) + 1
        
        if not assignee_tasks:
            return None
        
        max_tasks = max(assignee_tasks.values())
        min_tasks = min(assignee_tasks.values())
        
        # Check for imbalance
        if len(assignee_tasks) > 1 and max_tasks >= min_tasks * 2:
            overloaded = [name for name, count in assignee_tasks.items() if count == max_tasks]
            return f"⚖️  Workload imbalance: {overloaded[0]} has {max_tasks} tasks vs {min_tasks} on others"
        
        # Check for overload
        if max_tasks >= 6:
            overloaded = [name for name, count in assignee_tasks.items() if count >= 6]
            return f"🔥 High workload: {', '.join(overloaded)} has {max_tasks}+ active tasks"
        
        return None
    
    @staticmethod
    def _check_documentation_debt(items: List[Any]) -> str:
        """Check if documentation tasks are lagging"""
        in_review = [item for item in items if item.status == "In Review"]
        
        if not in_review:
            return None
        
        # Check for incomplete doc subtasks
        docs_incomplete = 0
        for item in in_review:
            for subtask in item.subtasks:
                label = subtask.get("label", "").lower()
                if "doc" in label or "readme" in label or "wiki" in label:
                    if not subtask.get("done", False):
                        docs_incomplete += 1
        
        if docs_incomplete >= 2:
            return f"📝 Documentation debt: {docs_incomplete} doc tasks incomplete in review"
        
        return None
    
    @staticmethod
    def _analyze_estimates(items: List[Any]) -> str:
        """Analyze estimate accuracy and velocity completion"""
        items_with_estimates = [item for item in items if item.estimate]
        
        if len(items_with_estimates) < 3:
            return None  # Not enough data
        
        done_items = [item for item in items_with_estimates if item.status == "Done"]
        in_progress_items = [item for item in items_with_estimates if item.status == "In Progress"]
        
        if done_items:
            done_velocity = sum(item.estimate.velocity for item in done_items)
            total_velocity = sum(item.estimate.velocity for item in items_with_estimates)
            
            completion_pct = (done_velocity / total_velocity * 100) if total_velocity > 0 else 0
            
            if completion_pct >= 70:
                return f"✅ Strong velocity completion: {done_velocity}/{total_velocity} points done"
        
        # Check for tasks with high velocity still in progress
        high_velocity_tasks = [
            item for item in in_progress_items 
            if item.percent >= 80 and item.estimate.velocity >= 8
        ]
        if high_velocity_tasks:
            return f"🎯 Consider breaking down large tasks ({len(high_velocity_tasks)} at 8+ velocity points)"
        
        return None


def generate_smart_insights(items: List[Any]) -> List[str]:
    """
    Convenience function to generate insights from a list of tasks.
    
    Args:
        items: List of ProgressItem objects from store.list_all()
    
    Usage:
        insights = generate_smart_insights(store.list_all())
    """
    return InsightsGenerator.generate_insights(items)
