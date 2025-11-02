"""
Base Agent Class - Foundation for all AI agents in the system
"""

from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass


@dataclass
class AgentTrace:
    """
    Represents a single action taken by an agent
    Used for transparency and debugging
    """
    agent_name: str
    step: str
    detail: str
    timestamp: str
    metadata: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> dict:
        return {
            "agent": self.agent_name,
            "step": self.step,
            "detail": self.detail,
            "ts": self.timestamp,
            "metadata": self.metadata or {}
        }


class BaseAgent:
    """
    Base class for all agents in the AgentVerse system
    
    Each agent:
    - Has a unique name and role
    - Logs actions as traces for transparency
    - Collaborates with other agents via the coordinator
    """
    
    def __init__(self, name: str, role: str, emoji: str = "🤖"):
        self.name = name
        self.role = role
        self.emoji = emoji
        self.traces: List[AgentTrace] = []
    
    def log_action(self, step: str, detail: str, metadata: Optional[Dict[str, Any]] = None) -> AgentTrace:
        """
        Log an action taken by this agent
        Returns the trace for immediate use
        """
        trace = AgentTrace(
            agent_name=f"{self.emoji} {self.name}",
            step=step,
            detail=detail,
            timestamp=datetime.utcnow().isoformat() + "Z",
            metadata=metadata
        )
        self.traces.append(trace)
        return trace
    
    def get_recent_traces(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get the most recent traces from this agent"""
        return [t.to_dict() for t in self.traces[-limit:]]
    
    def clear_traces(self):
        """Clear all traces (useful for testing)"""
        self.traces = []
    
    def get_status(self) -> Dict[str, Any]:
        """Get current status of this agent"""
        return {
            "name": self.name,
            "role": self.role,
            "emoji": self.emoji,
            "total_actions": len(self.traces),
            "last_action": self.traces[-1].to_dict() if self.traces else None
        }
