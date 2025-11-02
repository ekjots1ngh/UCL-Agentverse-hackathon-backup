"""
AgentCoordinator - Orchestrates collaboration between all agents

Responsibilities:
- Initialize and manage all agents
- Route tasks to appropriate agents
- Aggregate traces from all agents
- Provide unified agent status dashboard
- Coordinate multi-agent workflows
"""

from typing import Dict, List, Any, Optional
from datetime import datetime
from .base import BaseAgent
from .git_agent import GitAgent
from .jira_agent import JiraAgent
from .insight_agent import InsightAgent
from .chat_agent import ChatAgent


class AgentCoordinator:
    """
    Central coordinator for the AgentVerse multi-agent system
    
    Manages:
    - GitAgent (repository monitoring)
    - JiraAgent (issue tracking & blockers)
    - InsightAgent (strategic analysis)
    - ChatAgent (user interaction)
    """
    
    def __init__(self, frugal_mode: bool = True):
        self.frugal_mode = frugal_mode
        
        # Initialize all agents
        self.git_agent = GitAgent()
        self.jira_agent = JiraAgent()
        self.insight_agent = InsightAgent(frugal_mode=frugal_mode)
        self.chat_agent = ChatAgent()
        
        self.agents = {
            "git": self.git_agent,
            "jira": self.jira_agent,
            "insight": self.insight_agent,
            "chat": self.chat_agent
        }
        
        self.initialization_time = datetime.utcnow().isoformat() + "Z"
        
        # Log coordinator startup
        print(f"🤖 AgentCoordinator initialized with {len(self.agents)} agents")
        print(f"   🔀 GitAgent: {self.git_agent.role}")
        print(f"   📋 JiraAgent: {self.jira_agent.role}")
        print(f"   🧠 InsightAgent: {self.insight_agent.role}")
        print(f"   💬 ChatAgent: {self.chat_agent.role}")
        print(f"   Mode: {'FRUGAL (heuristics only)' if frugal_mode else 'FULL (with LLM)'}")
    
    def process_git_commit(
        self, 
        commit_data: Dict[str, Any], 
        task_key: str
    ) -> Dict[str, Any]:
        """
        Process a git commit through GitAgent and JiraAgent collaboration
        
        Workflow:
        1. GitAgent analyzes commit
        2. If checklist items matched, JiraAgent updates task
        3. Return combined traces showing collaboration
        """
        # GitAgent analyzes first
        git_result = self.git_agent.analyze_commit(commit_data, task_key)
        
        # If progress detected, JiraAgent syncs
        if git_result["matched_checklist_items"]:
            # Calculate new completion percentage
            item_count = len(git_result["matched_checklist_items"])
            estimated_progress_bump = min(item_count * 10, 25)  # Max 25% per commit
            
            jira_result = self.jira_agent.sync_task(
                task_key=task_key,
                new_status="In Progress",
                task_data={
                    "progress_bump": estimated_progress_bump,
                    "matched_items": git_result["matched_checklist_items"]
                }
            )
            
            return {
                "success": True,
                "git_analysis": git_result,
                "jira_sync": jira_result,
                "traces": self._combine_traces([git_result["traces"], jira_result["traces"]]),
                "collaboration": f"GitAgent → JiraAgent: {item_count} items matched, task updated"
            }
        
        return {
            "success": True,
            "git_analysis": git_result,
            "traces": git_result["traces"],
            "collaboration": "GitAgent: Commit analyzed, no task updates needed"
        }
    
    def get_weekly_insights(self, tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate weekly insights using InsightAgent
        """
        summary = self.insight_agent.generate_weekly_summary(tasks)
        
        return {
            "summary": summary,
            "agent": "InsightAgent",
            "traces": summary["traces"]
        }
    
    def answer_user_question(
        self, 
        question: str, 
        tasks: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Answer user question using ChatAgent + InsightAgent collaboration
        
        Workflow:
        1. ChatAgent receives question
        2. ChatAgent asks InsightAgent for deep analysis
        3. ChatAgent adds personality and returns answer
        """
        response = self.chat_agent.answer_question(
            question=question,
            tasks=tasks,
            insight_agent=self.insight_agent  # Enable collaboration
        )
        
        return {
            "response": response,
            "collaboration": "ChatAgent ↔ InsightAgent: Question analyzed collaboratively",
            "traces": response["traces"]
        }
    
    def get_all_agent_traces(self, limit_per_agent: int = 5) -> Dict[str, List[Dict]]:
        """
        Get recent traces from all agents to show collaboration
        """
        return {
            "git_agent": self.git_agent.get_recent_traces(limit=limit_per_agent),
            "jira_agent": self.jira_agent.get_recent_traces(limit=limit_per_agent),
            "insight_agent": self.insight_agent.get_recent_traces(limit=limit_per_agent),
            "chat_agent": self.chat_agent.get_recent_traces(limit=limit_per_agent),
        }
    
    def get_agent_dashboard(self) -> Dict[str, Any]:
        """
        Get comprehensive dashboard showing all agent statuses
        """
        return {
            "coordinator_status": {
                "initialized_at": self.initialization_time,
                "mode": "frugal" if self.frugal_mode else "full",
                "active_agents": len(self.agents)
            },
            "agents": {
                name: agent.get_status()
                for name, agent in self.agents.items()
            },
            "recent_activity": self.get_all_agent_traces(limit_per_agent=3),
            "collaboration_count": self._count_collaborations()
        }
    
    def _combine_traces(self, trace_lists: List[List[Dict]]) -> List[Dict]:
        """
        Combine traces from multiple agents in chronological order
        """
        all_traces = []
        for traces in trace_lists:
            all_traces.extend(traces)
        
        # Sort by timestamp
        all_traces.sort(key=lambda t: t.get("ts", ""))
        
        return all_traces
    
    def _count_collaborations(self) -> int:
        """
        Count the number of agent collaborations that have occurred
        """
        # Simplified: count total actions across all agents
        total_actions = sum(
            agent.get_status()["total_actions"]
            for agent in self.agents.values()
        )
        
        # Estimate collaborations as ~30% of total actions
        return int(total_actions * 0.3)
    
    def reset_all_agents(self):
        """
        Clear all agent traces (useful for testing)
        """
        for agent in self.agents.values():
            agent.clear_traces()
        
        print("🔄 All agents reset")
