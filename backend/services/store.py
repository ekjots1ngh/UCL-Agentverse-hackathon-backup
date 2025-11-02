from typing import Dict, List, Optional
from backend.schemas import ProgressItem


class Store:
    """
    In-memory store for ProgressItem objects.
    Can be extended to use SQLite for persistence.
    """
    def __init__(self, db_path: Optional[str] = None):
        self._items: Dict[str, ProgressItem] = {}
        self.db_path = db_path  # Reserved for future SQLite integration

    def upsert(self, item: ProgressItem):
        """Insert or update a ProgressItem."""
        self._items[item.jiraKey] = item

    def get(self, jira_key: str) -> Optional[ProgressItem]:
        """Get a ProgressItem by jiraKey."""
        return self._items.get(jira_key)

    def list_all(self) -> List[ProgressItem]:
        """List all ProgressItems."""
        return list(self._items.values())
