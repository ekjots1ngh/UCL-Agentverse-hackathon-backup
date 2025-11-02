import os

USE_LLM = os.getenv("FRUGAL_MODE", "true").lower() == "false"


def summarize_diff(diff_text: str, checklist: list[str]) -> str:
    """
    Summarize a git diff against a checklist.
    In frugal mode, returns a simple heuristic summary.
    With LLM enabled, would use AI to analyze the diff.
    """
    if not USE_LLM:
        return "(frugal) heuristic summary"
    # Plug in your preferred provider SDK here
    return "(llm) summarized diff"
