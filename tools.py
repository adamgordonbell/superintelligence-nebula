"""
Horizon tools wrapper for Simon Willison's llm CLI.

Usage:
    llm -m 4o-mini --functions tools.py --td --chain-limit 15 "What meetings do I have tomorrow?"
"""

import subprocess as _subprocess
import json as _json
from datetime import datetime as _datetime, timedelta as _timedelta


_HORIZON_DIR = "/Users/adam/sandbox/Momentum/goapp"


def _run_horizon_tool(tool_name: str, args: dict) -> str:
    """Run a horizon tool and return the result."""
    cmd = [
        "go", "run", "./cmd/horizon-tool", "tool",
        tool_name, _json.dumps(args)
    ]
    result = _subprocess.run(
        cmd,
        cwd=_HORIZON_DIR,
        capture_output=True,
        text=True
    )
    # Extract just the result section (between the ─── lines)
    output = result.stdout
    if "📄 Result:" in output:
        lines = output.split("📄 Result:")[1].split("📊 Length:")[0]
        # Remove the separator lines
        lines = lines.replace("─" * 61, "").strip()
        return lines
    if "❌ Error:" in output:
        return "Error: " + output.split("❌ Error:")[1].split("\n")[0].strip()
    return result.stdout + result.stderr


def get_current_date() -> str:
    """
    Get the current date and time. Use this to know what "today", "tomorrow", "this Friday" etc. means.

    Returns:
        Current date, day of week, and time.
    """
    now = _datetime.now()
    return f"Current date: {now.strftime('%Y-%m-%d')} ({now.strftime('%A')}), Time: {now.strftime('%I:%M %p')}"


def search_emails(query: str, account: str = "all", max_results: int = 10) -> str:
    """
    Search emails across Gmail accounts.

    Args:
        query: Gmail search query. Examples:
            - "from:amazon" - emails from Amazon
            - "subject:invoice" - invoices
            - "newer_than:7d" - last 7 days
            - "from:aircanada newer_than:30d" - Air Canada in last month
            - "has:attachment" - with attachments
            - "from:microsoft Azure" - Microsoft emails about Azure
        account: Which account to search - "all", "gmail", "corecursive", or "work"
        max_results: Maximum emails to return (1-50)

    Returns:
        Formatted list of matching emails with subject, sender, date, preview, and ID.
        Use the ID with get_email_details to fetch full content.
    """
    return _run_horizon_tool("search_emails", {
        "query": query,
        "account": account,
        "max_results": max_results
    })


def get_email_details(email_id: str, account: str) -> str:
    """
    Get the full content of a specific email by its ID.

    Args:
        email_id: The email ID from search results
        account: The account the email is from - "gmail", "corecursive", or "work"
                (shown in search results as "Account: work" etc.)

    Returns:
        Full email content including subject, from, to, date, and body text.
    """
    return _run_horizon_tool("get_email_details", {
        "email_ids": [email_id],
        "account": account
    })


def get_calendar(start_date: str = None, end_date: str = None) -> str:
    """
    Get calendar events for a date range.

    Args:
        start_date: Start date in YYYY-MM-DD format. Use get_current_date() first to know today's date.
        end_date: End date in YYYY-MM-DD format.

    If no dates provided, returns today and the next 2 days.

    Returns:
        Formatted calendar with events, times, attendees, and meeting details.
    """
    today = _datetime.now()

    if start_date is None:
        start_date = today.strftime("%Y-%m-%d")
    elif start_date == "today":
        start_date = today.strftime("%Y-%m-%d")
    elif start_date == "tomorrow":
        start_date = (today + _timedelta(days=1)).strftime("%Y-%m-%d")

    if end_date is None:
        # Default to 2 days from start
        end_date = (today + _timedelta(days=2)).strftime("%Y-%m-%d")
    elif end_date == "today":
        end_date = (today + _timedelta(days=1)).strftime("%Y-%m-%d")
    elif end_date == "tomorrow":
        end_date = (today + _timedelta(days=2)).strftime("%Y-%m-%d")

    return _run_horizon_tool("get_calendar", {
        "start_date": start_date,
        "end_date": end_date
    })


# Quick test
if __name__ == "__main__":
    print("Testing get_current_date...")
    print(get_current_date())
    print("\n" + "="*50 + "\n")
    print("Testing search_emails...")
    print(search_emails("newer_than:1d", account="work", max_results=3))
    print("\n" + "="*50 + "\n")
    print("Testing get_email_details...")
    print(get_email_details("19c270bf5b5fd718", account="work"))
    print("\n" + "="*50 + "\n")
    print("Testing get_calendar...")
    print(get_calendar())
