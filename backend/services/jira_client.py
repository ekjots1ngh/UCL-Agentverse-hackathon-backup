import os
import re

JIRA_BASE_URL = os.getenv("JIRA_BASE_URL")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")


class Jira:
    """JIRA client for issue management."""
    
    @staticmethod
    def parse_key_from_branch(branch: str):
        """
        Extract JIRA key from a branch name.
        Example: "BRANCH-123-feature-x" -> "BRANCH-123"
        Matches ABC-123, BRANCH-42, etc.
        """
        m = re.search(r"([A-Z][A-Z0-9]+-\d+)", branch)
        return m.group(1) if m else None

    def get_issue(self, key: str):
        """Minimal stub for hackathon - integrate REST if you need real data."""
        return {"key": key, "summary": key, "description": ""}
    
    def search_issues(self, jql: str, max_results: int = 50):
        """
        Search JIRA issues using JQL (JIRA Query Language).
        
        Args:
            jql: JQL query string (e.g., "project=ABC ORDER BY updated DESC")
            max_results: Maximum number of results to return
            
        Returns:
            List of issue dicts with key, summary, status, etc.
            
        Example:
            jira.search_issues("project=ABC ORDER BY updated DESC")
        """
        # Stub implementation - would call JIRA REST API in production
        # POST /rest/api/3/search with body: {"jql": jql, "maxResults": max_results}
        
        # Demo: return mock issues based on JQL
        if "project=" in jql:
            project_match = re.search(r"project\s*=\s*([A-Z0-9]+)", jql, re.IGNORECASE)
            project = project_match.group(1) if project_match else "DEMO"
            
            return [
                {
                    "key": f"{project}-{i}",
                    "summary": f"Demo task {i}",
                    "status": ["To Do", "In Progress", "In Review", "Done"][i % 4],
                    "description": f"Auto-synced from JIRA project {project}"
                }
                for i in range(1, min(max_results + 1, 13))
            ]
        return []

    def transition_issue(self, key: str, target_state: str):
        """Stub: invoke JIRA transitions API in production."""
        return True

    def add_comment(self, key: str, text: str):
        """Stub: invoke JIRA add comment API in production."""
        return True

