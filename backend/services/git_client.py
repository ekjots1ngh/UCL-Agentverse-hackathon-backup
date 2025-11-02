from typing import Tuple, Optional


def parse_branch_from_webhook(payload: dict) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """
    Parse webhook payload to extract branch, commit SHA, and commit message.
    Returns (branch, commit_sha, commit_message) from a GitHub/GitLab webhook payload.
    """
    # GitHub push
    if payload.get("ref") and payload.get("head_commit"):
        ref = payload["ref"]  # e.g., refs/heads/BRANCH-123-login
        branch = ref.split("/")[-1]
        commit = payload["head_commit"].get("id")
        message = payload["head_commit"].get("message")
        return branch, commit, message

    # GitLab push
    if payload.get("ref") and payload.get("commits"):
        ref = payload["ref"]
        branch = ref.split("/")[-1]
        commits = payload.get("commits") or []
        if commits:
            return branch, commits[-1].get("id"), commits[-1].get("message")
        return branch, None, None

    # PR/MR events could be added similarly; default to None
    return None, None, None
