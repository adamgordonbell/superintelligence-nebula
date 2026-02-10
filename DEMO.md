# Demo Test Cases

Example commands showing the LLM agent with email and calendar tools.

## Setup

```bash
cd ~/para/projects/superintelligence-nebula

# Option 1: Self-hosted GLM-4.7-Flash (after pulumi up)
llm openai-models add glm47 --api-base http://<ec2-ip>:8000/v1 --api-key dummy

# Option 2: OpenRouter (quick testing, no GPU needed)
llm aliases set glm47 openrouter/z-ai/glm-4.7
```

### Model options

| Alias | Backend | Notes |
|-------|---------|-------|
| `glm47` | Self-hosted vLLM | GLM-4.7-Flash on g6e.xlarge, `pulumi up` first |
| `glm47` | OpenRouter | Quick testing, no GPU needed (uses full GLM-4.7) |

## Test Cases

### 1. Weekly Planning Assistant

Ask for a week overview combining calendar and email:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "What's today's date? Then check my calendar for this week and also search for any emails about meetings or events I should attend."
```

**What it does:** Calls `get_current_date()`, then `get_calendar()` for the week, then `search_emails()` for meeting-related messages. Synthesizes into a weekly plan.

---

### 2. Deadline Tracker

Find upcoming deadlines from email:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "Search my work email for Azure-related messages from the last week and tell me what deadlines I need to be aware of. Read the full details of any important ones."
```

**What it does:** Searches for Azure emails, fetches full content of relevant ones, extracts deadlines and action items.

---

### 3. Meeting Prep

Prepare for a specific meeting:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "I have a meeting with Arun coming up. Check my calendar to find when it is, and search my email for any recent threads with Arun so I can prepare."
```

llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "I have a meeting with Arun coming up. Check my calendar to find when it is, and search my email for any recent threads. Whta is the summary?"

**What it does:** Searches calendar for meetings with specific person, searches email for context.

---

### 4. Simple Calendar Check

Quick calendar lookup:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "What meetings do I have tomorrow?"
```

**What it does:** Single tool call to get tomorrow's calendar.

---

### 5. Email Search + Analysis

Find and analyze specific emails:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "Search for emails from GitHub in the last 3 days and summarize any action items or things I need to review."
```

**What it does:** Searches for GitHub notifications, analyzes PR reviews, security alerts, etc.

---

### 6. Event Discovery

Find events to attend:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "Search my email for any invitations to AI-related events, conferences, or hackathons. What's coming up that I might want to attend?"
```

**What it does:** Searches for event invitations, extracts dates and details.

---

### 7. Workshop Planner (Best Demo)

Find upcoming workshops and related emails:

```bash
llm -m glm47 --functions tools.py --td --chain-limit 15 \
  "I have some workshops coming up. Can you find them? In the next 90 days? Any related emails?"
```

**What it does:**
- Gets current date
- Fetches 90 days of calendar
- Identifies workshop events
- Searches for presenter notifications and workshop-related emails
- Fetches full email details
- Summarizes with dates and offers follow-up

This is a great demo because it shows multi-step reasoning across both calendar and email with real actionable output.

---

## Tips

- Use `--td` to see tool calls in action (great for demos)
- Use `--chain-limit 15` to allow more complex multi-step reasoning
- The `account` parameter can be "all", "work", "gmail", or "corecursive"
- Gmail search syntax works: `from:`, `subject:`, `newer_than:`, `has:attachment`, etc.

## Available Tools

| Tool | Description |
|------|-------------|
| `get_current_date()` | Returns current date/time so LLM knows "today" |
| `search_emails(query, account, max_results)` | Gmail search across accounts |
| `get_email_details(email_id, account)` | Fetch full email content |
| `get_calendar(start_date, end_date)` | Get calendar events for date range |
