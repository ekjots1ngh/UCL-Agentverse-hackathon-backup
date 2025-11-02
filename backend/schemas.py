from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class RepoReadmeSummary(BaseModel):
    description: str
    techStack: List[str]
    contributors: List[str]


class RepoMetadata(BaseModel):
    url: str
    readmeSummary: RepoReadmeSummary


class Estimate(BaseModel):
    ratio: float  # Completion ratio (0.0 - 1.0)
    velocity: int  # Story points or velocity metric
    eta_days: float  # Estimated time to completion in days


class ProgressItem(BaseModel):
    jiraKey: str
    title: str
    branch: str
    status: str
    priority: Optional[str] = None  # High, Medium, Low, etc.
    assignee: Optional[str] = None  # Username or email
    percent: int
    updatedAt: str
    subtasks: List[Dict[str, Any]]
    lastCommit: Optional[Dict[str, Any]] = None
    estimate: Optional[Estimate] = None
    traces: List[Dict[str, Any]] = []
    repo: Optional[RepoMetadata] = None


# Legacy schemas for backward compatibility
class Commit(BaseModel):
    id: Optional[str]
    message: Optional[str]
    added: Optional[List[str]] = []
    removed: Optional[List[str]] = []
    modified: Optional[List[str]] = []


class WebhookPayload(BaseModel):
    source: str
    repo: Optional[str]
    branch: Optional[str]
    commit_messages: List[str] = []
    changed_files: List[str] = []
    raw: Dict[str, Any]
    received_at: str


class Progress(BaseModel):
    jira_key: str
    state: Dict[str, Any]
    updated_at: Optional[str]


