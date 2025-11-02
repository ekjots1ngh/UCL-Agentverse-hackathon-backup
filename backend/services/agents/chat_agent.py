"""
ChatAgent - Interactive Q&A agent with personality

Responsibilities:
- Answer user questions in real-time
- Use contextual awareness from other agents
- Add personality and emojis to responses
- Coordinate with InsightAgent for deep analysis
"""

from typing import Dict, List, Any
from .base import BaseAgent


class ChatAgent(BaseAgent):
    """
    Interactive conversational agent for user Q&A
    """
    
    def __init__(self):
        super().__init__(
            name="ChatAgent",
            role="Interactive Assistant & User Interface",
            emoji="💬"
        )
        self.conversation_history: List[Dict[str, str]] = []
    
    def answer_question(
        self, 
        question: str, 
        tasks: List[Dict[str, Any]],
        insight_agent: Any = None
    ) -> Dict[str, Any]:
        """
        Answer a user question with personality and context
        
        Args:
            question: User's question
            tasks: Current task list for context
            insight_agent: Optional InsightAgent for deep analysis
        
        Returns:
            Response with answer, traces, and metadata
        """
        self.log_action(
            step="question_received",
            detail=f"User asks: {question[:50]}{'...' if len(question) > 50 else ''}",
            metadata={"question": question}
        )
        
        # Use InsightAgent if available for smart analysis
        if insight_agent:
            answer = insight_agent.analyze_specific_question(question, tasks)
        else:
            answer = self._basic_answer(question, tasks)
        
        # Add personality
        answer = self._add_personality(answer, question)
        
        # Store in conversation history
        self.conversation_history.append({
            "question": question,
            "answer": answer,
            "timestamp": self.traces[-1].timestamp if self.traces else ""
        })
        
        self.log_action(
            step="answer_generated",
            detail=f"Response ready ({len(answer)} chars)",
            metadata={"answer_preview": answer[:80]}
        )
        
        return {
            "question": question,
            "answer": answer,
            "confidence": "high" if insight_agent else "medium",
            "traces": self.get_recent_traces(limit=2)
        }
    
    def _basic_answer(self, question: str, tasks: List[Dict[str, Any]]) -> str:
        """
        Basic pattern-matching answer (fallback if no InsightAgent)
        """
        question_lower = question.lower()
        
        if "hello" in question_lower or "hi" in question_lower:
            return "Hey there! 👋 I'm your AgentVerse assistant. I can help you track progress, find blockers, and answer questions about your sprint!"
        
        elif "help" in question_lower:
            return "I can help you with:\n• Sprint progress and velocity\n• Blocked or stuck tasks\n• Review queue status\n• Task completion rates\n\nJust ask me anything!"
        
        else:
            total = len(tasks)
            done = sum(1 for t in tasks if t.get("status") == "Done")
            return f"Looking at your {total} tasks, {done} are done. How else can I help?"
    
    def _add_personality(self, answer: str, question: str) -> str:
        """
        Add personality and context to the response
        """
        # If answer is negative/concerning, add encouragement
        if any(word in answer.lower() for word in ["block", "behind", "stuck", "slow"]):
            answer += "\n\n💡 Don't worry! I can help you identify quick wins to get back on track."
        
        # If answer is positive, add celebration
        elif any(word in answer.lower() for word in ["excellent", "great", "on track", "✓"]):
            answer += "\n\n🎉 Keep up the momentum!"
        
        # Add helpful follow-up if question was generic
        if "?" in question and len(question.split()) < 5:
            answer += "\n\n❓ Want more details? Just ask!"
        
        return answer
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """
        Get summary of recent conversations
        """
        self.log_action(
            step="conversation_summary_requested",
            detail=f"Retrieving {len(self.conversation_history)} conversation(s)"
        )
        
        return {
            "total_conversations": len(self.conversation_history),
            "recent": self.conversation_history[-5:],  # Last 5
            "most_common_topics": self._identify_topics()
        }
    
    def _identify_topics(self) -> List[str]:
        """
        Identify common topics from conversation history
        """
        topics = []
        all_questions = " ".join(c["question"].lower() for c in self.conversation_history)
        
        topic_keywords = {
            "blockers": ["block", "stuck", "problem"],
            "velocity": ["velocity", "speed", "progress", "fast"],
            "review": ["review", "approval", "merge"],
            "completion": ["done", "complete", "finish"]
        }
        
        for topic, keywords in topic_keywords.items():
            if any(kw in all_questions for kw in keywords):
                topics.append(topic)
        
        return topics[:3]  # Top 3 topics
