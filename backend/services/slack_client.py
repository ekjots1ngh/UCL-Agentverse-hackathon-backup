# services/slack_client.py
import httpx
import os

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_CHANNEL = os.getenv("SLACK_CHANNEL_ID")


class Slack:
    """Slack client for posting progress cards."""
    
    def post_progress_card(self, item: dict):
        """
        Post a rich progress card to Slack.
        
        Expected item structure:
        {
            "jiraKey": "PROJ-123",
            "title": "Feature title",
            "branch": "feature/proj-123-my-feature",
            "status": "in_progress",
            "percent": 60,
            "subtasks": [
                {"label": "Task 1", "done": True},
                {"label": "Task 2", "done": False}
            ]
        }
        """
        if not (SLACK_BOT_TOKEN and SLACK_CHANNEL):
            return
            
        blocks = [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*{item['jiraKey']} — {item['title']}*"
                }
            },
            {
                "type": "context",
                "elements": [
                    {
                        "type": "mrkdwn",
                        "text": f"Branch `{item['branch']}` • {item['percent']}% • *{item['status']}*"
                    }
                ]
            },
            {
                "type": "divider"
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "*Subtasks*\n" + '\n'.join([
                        f"{'✅' if s['done'] else '⬜️'} {s['label']}" 
                        for s in item.get('subtasks', [])
                    ])
                }
            },
        ]
        
        with httpx.Client(timeout=10) as c:
            c.post(
                "https://slack.com/api/chat.postMessage",
                headers={"Authorization": f"Bearer {SLACK_BOT_TOKEN}"},
                json={"channel": SLACK_CHANNEL, "blocks": blocks}
            )


