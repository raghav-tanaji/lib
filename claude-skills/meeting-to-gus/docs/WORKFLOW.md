# Google Meet to GUS Workflow

Since MCP tools are only accessible within Claude Code, here's the correct workflow:

## Option 1: Ask Claude Code Directly (Recommended)

Just ask me in Claude Code:

```
Process meetings from the last 3 days and update GUS work items
```

Or more specifically:

```
Search for "standup" meetings from the last 3 days, extract W-numbers 
and action items, then update the GUS work items
```

I'll:
1. Search Google Meet transcripts
2. Extract W-numbers and key info
3. Show you what I'll update (dry-run)
4. Update GUS work items with your approval

## Option 2: Manual Process with Helper Script

### Step 1: Get Meeting Transcripts

In Claude Code, ask:
```
Search for meetings with "standup" from the last 3 days
```

I'll return the meeting list.

### Step 2: Analyze a Specific Transcript

```
Get the transcript for [meeting ID/URL] and extract W-numbers and action items
```

I'll analyze it and give you structured output.

### Step 3: Update GUS

Use the helper script:

```bash
# Single update
python3 update_gus_from_transcript.py W-12345678 "
## Meeting Update - 2026-04-04
**Meeting:** Daily Standup

**Action Items:**
- Fix login bug - @john
- Review PR #123 - @jane

**Blockers:**
- Waiting on API team for endpoint
"

# Batch update from JSON
cat > updates.json << 'EOF'
{
  "W-12345678": "Meeting update text here",
  "W-87654321": "Another update here"
}
EOF

python3 update_gus_from_transcript.py --file updates.json
```

## Option 3: Create a Custom Skill

For frequent use, create a Claude Code skill:

### Create `.claude/skills/update-gus-from-meets.md`

```markdown
---
name: update-gus-from-meets
trigger_patterns:
  - "update gus from meetings"
  - "sync meetings to gus"
---

Search for Google Meet transcripts from the specified time period (default: last 3 days),
extract W-numbers and key information, then update the relevant GUS work items.

Steps:
1. Use mcp__plugin_google_google__meeting_notes_search to find recent meetings
2. For each meeting, use mcp__plugin_google_google__docs_get to fetch transcript
3. Extract W-numbers (format: W-12345678) and key info (action items, decisions, blockers)
4. For each W-number, query GUS work item details
5. Format meeting notes and update GUS work item Details__c field
6. Provide summary of updates

Always show a preview before making updates and ask for confirmation.
```

Then use it:
```
/update-gus-from-meets --days 7
```

## Option 4: Automated with Cron + Claude Code

Create a cron job that triggers Claude Code:

```bash
# Add to crontab (run at 10 AM daily)
0 10 * * * cd /path/to/repo && echo "Process standup meetings from yesterday and update GUS" | claude --print >> /tmp/gus_sync.log 2>&1
```

## Quick Examples

### Process Last Week's Standups
```
Hey Claude, search for "standup" meetings from the last 7 days,
extract any W-numbers mentioned, and update those GUS work items
with the meeting notes. Show me what you'll update first.
```

### Process Specific Meeting
```
Get the transcript from this meeting:
https://docs.google.com/document/d/ABC123/edit

Extract W-numbers and action items, then update the work items.
```

### Batch Process Multiple Meetings
```
Search for meetings with "sprint planning" or "retrospective" 
from last week, extract all W-numbers, and update them with
relevant notes from each meeting.
```

## Helper Script Reference

The `update_gus_from_transcript.py` script is useful for manual updates:

```bash
# Check work item before updating
sf data query --target-org gus --query "
  SELECT Name, Subject__c, Status__c, Details__c 
  FROM ADM_Work__c 
  WHERE Name = 'W-12345678'
" --json | jq

# Update single work item
python3 update_gus_from_transcript.py W-12345678 "Meeting notes..."

# Dry run to preview
python3 update_gus_from_transcript.py --dry-run --file updates.json

# Replace instead of append
python3 update_gus_from_transcript.py --replace W-12345678 "New content"
```

## Tips

1. **Always start with a dry-run**: Ask me to show you what I'll update before applying
2. **Be specific about time range**: "last 3 days" or "from April 1 to April 4"
3. **Filter by meeting type**: "standup meetings" or "sprint planning"
4. **Review before pushing**: Check the formatted updates look good
5. **Batch similar meetings**: Process all standups together for consistency

## Workflow I Use Internally

When you ask me to process meetings, I:

1. Call `mcp__plugin_google_google__meeting_notes_search` with your criteria
2. For each meeting found, call `mcp__plugin_google_google__docs_get`
3. Analyze transcript to extract:
   - W-numbers (regex: `\bW-\d{8,}\b`)
   - Action items (look for "TODO", "action item", "@mentions")
   - Decisions (look for "decided", "agreed", "will")
   - Blockers (look for "blocked", "waiting on", "dependency")
4. Query GUS for each W-number to get current details
5. Format updates with meeting context
6. Show you the preview
7. After your approval, update each work item via SF CLI

This ensures you have full visibility and control over what gets updated.
