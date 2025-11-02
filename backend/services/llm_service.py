"""
LLM Service - Real AI Integration with OpenAI

Supports:
- GPT-4 for advanced insights
- Smart fallback to heuristics if API unavailable
- Configurable via OPENAI_API_KEY environment variable
- Token counting and cost tracking
"""

import os
from typing import Dict, List, Any, Optional
import json


class LLMService:
    """
    Intelligent LLM service with graceful degradation
    
    - Tries OpenAI GPT-4 first
    - Falls back to heuristics if API key missing or quota exceeded
    - Tracks API usage and costs
    """
    
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.enabled = bool(self.api_key)
        self.model = "gpt-4o-mini"  # Fast and cheap
        self.total_tokens = 0
        self.total_cost = 0.0
        
        # Try importing openai
        self.openai_available = False
        if self.enabled:
            try:
                import openai
                self.client = openai.OpenAI(api_key=self.api_key)
                self.openai_available = True
                print(f"🤖 LLM Service: OpenAI enabled with {self.model}")
            except ImportError:
                print("⚠️ LLM Service: openai package not installed, using heuristics only")
            except Exception as e:
                print(f"⚠️ LLM Service: OpenAI initialization failed: {e}")
        else:
            print("💡 LLM Service: No API key, using heuristics only (FRUGAL MODE)")
    
    def generate_insight(
        self, 
        tasks: List[Dict[str, Any]], 
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate AI-powered insights about project status
        
        Args:
            tasks: List of task data
            context: Optional context about what kind of insight to generate
        
        Returns:
            Insight with text, confidence, source (llm or heuristic)
        """
        if not self.openai_available:
            return self._fallback_insight(tasks, context)
        
        try:
            # Prepare task summary for LLM
            task_summary = self._prepare_task_summary(tasks)
            
            # Create prompt
            prompt = self._create_insight_prompt(task_summary, context)
            
            # Call OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert project manager analyzing sprint data. Provide concise, actionable insights in 2-3 sentences. Use emojis for clarity."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=150
            )
            
            insight_text = response.choices[0].message.content.strip()
            
            # Track usage
            tokens = response.usage.total_tokens
            cost = self._calculate_cost(tokens)
            self.total_tokens += tokens
            self.total_cost += cost
            
            return {
                "insight": insight_text,
                "confidence": "high",
                "source": "llm",
                "model": self.model,
                "tokens": tokens,
                "cost": f"${cost:.4f}"
            }
        
        except Exception as e:
            print(f"⚠️ LLM API call failed: {e}, falling back to heuristics")
            return self._fallback_insight(tasks, context)
    
    def parse_natural_query(self, query: str, tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Parse natural language query into structured filter
        
        Examples:
        - "Show tasks for Alice" → {"assignee": "alice"}
        - "High priority tasks in progress" → {"priority": "High", "status": "In Progress"}
        - "What's blocking Bob?" → {"assignee": "bob", "blocked": True}
        """
        if not self.openai_available:
            return self._fallback_query_parser(query)
        
        try:
            # Create parsing prompt
            prompt = f"""Parse this natural language query into a JSON filter for task data.

Query: "{query}"

Available fields:
- assignee (string): team member name
- priority (string): "High", "Medium", "Low"
- status (string): "To Do", "In Progress", "In Review", "Done"
- jiraKey (string): task key like "AGV-102"
- title (string): task title (substring match)
- blocked (boolean): tasks with completion < 30%
- quick_wins (boolean): tasks with completion >= 80%

Return only valid JSON with matched fields. Example:
{{"assignee": "alice", "priority": "High"}}"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a query parser. Return only valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=100
            )
            
            parsed_json = response.choices[0].message.content.strip()
            
            # Extract JSON from markdown code blocks if present
            if "```json" in parsed_json:
                parsed_json = parsed_json.split("```json")[1].split("```")[0].strip()
            elif "```" in parsed_json:
                parsed_json = parsed_json.split("```")[1].split("```")[0].strip()
            
            filters = json.loads(parsed_json)
            
            # Track usage
            tokens = response.usage.total_tokens
            self.total_tokens += tokens
            
            return {
                "filters": filters,
                "original_query": query,
                "source": "llm",
                "confidence": "high"
            }
        
        except Exception as e:
            print(f"⚠️ Query parsing failed: {e}, using fallback")
            return self._fallback_query_parser(query)
    
    def predict_eta(
        self, 
        task: Dict[str, Any], 
        historical_velocity: float
    ) -> Dict[str, Any]:
        """
        Predict ETA using simple ML regression
        
        Formula: ETA = (100 - completion) / (velocity * priority_multiplier)
        
        Priority multipliers:
        - High: 1.5x (faster)
        - Medium: 1.0x
        - Low: 0.7x (slower)
        """
        completion = task.get("percent", 0)
        priority = task.get("priority", "Medium")
        
        # Priority multiplier
        multipliers = {"High": 1.5, "Medium": 1.0, "Low": 0.7}
        priority_mult = multipliers.get(priority, 1.0)
        
        # Calculate ETA
        remaining = 100 - completion
        effective_velocity = max(historical_velocity, 1.0) * priority_mult
        
        eta_days = remaining / (effective_velocity * 10)  # Normalize
        
        # Confidence based on data quality
        confidence = "high" if historical_velocity >= 5 else "medium" if historical_velocity >= 2 else "low"
        
        return {
            "eta_days": round(eta_days, 1),
            "confidence": confidence,
            "factors": {
                "completion": f"{completion}%",
                "priority": priority,
                "velocity": round(historical_velocity, 1),
                "priority_multiplier": priority_mult
            },
            "source": "ml_regression"
        }
    
    def _prepare_task_summary(self, tasks: List[Dict[str, Any]]) -> str:
        """Prepare concise summary of tasks for LLM"""
        total = len(tasks)
        done = sum(1 for t in tasks if t.get("status") == "Done")
        in_progress = sum(1 for t in tasks if t.get("status") == "In Progress")
        in_review = sum(1 for t in tasks if t.get("status") == "In Review")
        avg_completion = sum(t.get("percent", 0) for t in tasks) / total if total else 0
        
        high_priority = sum(1 for t in tasks if t.get("priority") == "High")
        
        return f"""Project Status:
- Total tasks: {total}
- Done: {done} ({done/total*100:.0f}%)
- In Progress: {in_progress}
- In Review: {in_review}
- Average completion: {avg_completion:.0f}%
- High priority tasks: {high_priority}"""
    
    def _create_insight_prompt(self, task_summary: str, context: Optional[str]) -> str:
        """Create prompt for insight generation"""
        base_prompt = f"{task_summary}\n\n"
        
        if context:
            base_prompt += f"Context: {context}\n\n"
        
        base_prompt += "Provide 2-3 actionable insights about this sprint. Focus on velocity, blockers, and recommendations."
        
        return base_prompt
    
    def _calculate_cost(self, tokens: int) -> float:
        """
        Calculate cost for GPT-4o-mini
        Pricing: $0.150 per 1M input tokens, $0.600 per 1M output tokens
        Simplified: assume 50/50 split
        """
        avg_cost_per_1m = (0.150 + 0.600) / 2
        return (tokens / 1_000_000) * avg_cost_per_1m
    
    def _fallback_insight(self, tasks: List[Dict[str, Any]], context: Optional[str]) -> Dict[str, Any]:
        """Fallback to heuristic-based insights"""
        total = len(tasks)
        done = sum(1 for t in tasks if t.get("status") == "Done")
        avg_completion = sum(t.get("percent", 0) for t in tasks) / total if total else 0
        
        if avg_completion >= 70:
            insight = f"🚀 Sprint is on track! {done}/{total} tasks done ({avg_completion:.0f}% avg). Keep the momentum!"
        elif avg_completion >= 40:
            insight = f"📊 Moderate progress: {done}/{total} tasks done ({avg_completion:.0f}% avg). Focus on high-priority items to accelerate."
        else:
            insight = f"⚠️ Sprint behind schedule: only {avg_completion:.0f}% average completion. Consider redistributing workload."
        
        return {
            "insight": insight,
            "confidence": "medium",
            "source": "heuristic",
            "model": "rule-based"
        }
    
    def _fallback_query_parser(self, query: str) -> Dict[str, Any]:
        """Fallback query parser using simple keyword matching"""
        query_lower = query.lower()
        filters = {}
        
        # Extract assignee
        for name in ["alice", "bob", "carol", "david"]:
            if name in query_lower:
                filters["assignee"] = name
                break
        
        # Extract priority
        if "high priority" in query_lower or "urgent" in query_lower:
            filters["priority"] = "High"
        elif "low priority" in query_lower:
            filters["priority"] = "Low"
        
        # Extract status
        if "in progress" in query_lower or "working on" in query_lower:
            filters["status"] = "In Progress"
        elif "done" in query_lower or "complete" in query_lower:
            filters["status"] = "Done"
        elif "review" in query_lower:
            filters["status"] = "In Review"
        elif "todo" in query_lower or "not started" in query_lower:
            filters["status"] = "To Do"
        
        # Extract special conditions
        if "block" in query_lower or "stuck" in query_lower:
            filters["blocked"] = True
        
        if "quick win" in query_lower or "almost done" in query_lower:
            filters["quick_wins"] = True
        
        return {
            "filters": filters,
            "original_query": query,
            "source": "keyword_matching",
            "confidence": "medium" if filters else "low"
        }
    
    def get_stats(self) -> Dict[str, Any]:
        """Get LLM usage statistics"""
        return {
            "enabled": self.enabled,
            "openai_available": self.openai_available,
            "model": self.model if self.openai_available else "heuristics",
            "total_tokens": self.total_tokens,
            "total_cost": f"${self.total_cost:.4f}",
            "mode": "AI" if self.openai_available else "FRUGAL"
        }
