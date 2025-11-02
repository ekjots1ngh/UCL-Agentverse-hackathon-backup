"""
Real-Time Events Service

Provides Server-Sent Events (SSE) for live dashboard updates

Events emitted:
- task_updated: When a task changes
- agent_action: When an agent performs an action
- insight_generated: When new insights are available
- metrics_changed: When KPIs update
"""

from datetime import datetime
from typing import Dict, Any, AsyncGenerator
import asyncio
import json


class EventBroadcaster:
    """
    Manages real-time event broadcasting to connected clients
    """
    
    def __init__(self):
        self.clients = []
        self.event_history = []
        self.max_history = 100
    
    async def subscribe(self) -> AsyncGenerator[str, None]:
        """
        Subscribe to event stream
        
        Yields Server-Sent Event formatted messages
        """
        queue = asyncio.Queue()
        self.clients.append(queue)
        
        try:
            # Send initial connection event
            yield self._format_sse({
                "event": "connected",
                "data": {"timestamp": datetime.utcnow().isoformat() + "Z"}
            })
            
            # Send event history
            for event in self.event_history[-10:]:  # Last 10 events
                yield self._format_sse(event)
            
            # Stream new events
            while True:
                event = await queue.get()
                yield self._format_sse(event)
        
        finally:
            self.clients.remove(queue)
    
    async def broadcast(self, event_type: str, data: Dict[str, Any]):
        """
        Broadcast an event to all connected clients
        
        Args:
            event_type: Type of event (task_updated, agent_action, etc.)
            data: Event payload
        """
        event = {
            "event": event_type,
            "data": data,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
        
        # Add to history
        self.event_history.append(event)
        if len(self.event_history) > self.max_history:
            self.event_history.pop(0)
        
        # Broadcast to all clients
        for queue in self.clients:
            await queue.put(event)
    
    def _format_sse(self, event: Dict[str, Any]) -> str:
        """
        Format event as Server-Sent Event
        
        Format:
        event: <event_type>
        data: <json_payload>
        
        """
        event_type = event.get("event", "message")
        data = event.get("data", {})
        
        return f"event: {event_type}\ndata: {json.dumps(data)}\n\n"
    
    def get_stats(self) -> Dict[str, Any]:
        """Get broadcaster statistics"""
        return {
            "connected_clients": len(self.clients),
            "total_events": len(self.event_history),
            "event_types": self._count_event_types()
        }
    
    def _count_event_types(self) -> Dict[str, int]:
        """Count events by type"""
        counts = {}
        for event in self.event_history:
            event_type = event.get("event", "unknown")
            counts[event_type] = counts.get(event_type, 0) + 1
        return counts


# Global broadcaster instance
event_broadcaster = EventBroadcaster()
