"""
Multi-Agent Intelligence Layer for AgentVerse

A cohesive system of collaborating AI agents:
- GitAgent: Watches repos, analyzes commits, tracks velocity
- JiraAgent: Syncs issues, detects blockers, monitors review queues
- InsightAgent: Generates weekly summaries using LLM or heuristics
- ChatAgent: Interactive Q&A with contextual awareness
- Coordinator: Orchestrates agent collaboration and trace logging
"""

from .base import BaseAgent, AgentTrace
from .git_agent import GitAgent
from .jira_agent import JiraAgent
from .insight_agent import InsightAgent
from .chat_agent import ChatAgent
from .coordinator import AgentCoordinator

__all__ = [
    'BaseAgent',
    'AgentTrace',
    'GitAgent',
    'JiraAgent',
    'InsightAgent',
    'ChatAgent',
    'AgentCoordinator',
]
