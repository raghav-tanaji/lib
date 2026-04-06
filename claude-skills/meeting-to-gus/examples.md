# Meeting to GUS Skill - Usage Guide

A Claude Code skill that automates processing Google Meet transcripts and updating/creating GUS work items.

## Quick Start

### Method 1: Use the Skill Command

```bash
/meeting-to-gus
```

Then answer the prompts:
1. Meeting name (e.g., "MLM daily sync")
2. Date (e.g., "last Thursday", "April 3", "yesterday")
3. Clone source W-number (optional - press Enter for default)
4. Theme tag (optional - e.g., "AI-Model-Automation-FY27")

### Method 2: Natural Language

Just ask in natural language:

```
Process the MLM daily sync meeting from last Thursday and update GUS
```

```
Sync yesterday's standup meeting to work items
```

```
Update GUS from the EMS India team meeting on April 3
```

Claude will recognize these as meeting-to-gus skill triggers and invoke the workflow automatically.

---

## What the Skill Does

```
┌─────────────────────────────────────────────────────────────┐
│                    Meeting to GUS Workflow                  │
└─────────────────────────────────────────────────────────────┘

1. 🔍 Search Meeting
   ↓
2. 📄 Fetch Transcript
   ↓
3. 🤖 Analyze Content
   ├─ Extract W-numbers
   ├─ Find action items
   ├─ Identify blockers
   └─ Extract decisions
   ↓
4. 📊 Query Your Work Items
   ↓
5. 🎯 Map Topics
   ├─ Match to existing work items
   └─ Identify unmatched topics
   ↓
6. ✅ Confirm with User
   ↓
7. 📝 Update Matched Work Items
   └─ Append meeting notes as bullet points
   ↓
8. ➕ Create New Work Items
   └─ Clone from template, update subject/description
   ↓
9. 🏷️ Tag with Theme (optional)
   ↓
10. 📄 Generate Summary Report

DONE! ✨
```

---

## Examples

### Example 1: Daily Standup

```
User: /meeting-to-gus

Claude: What meeting would you like to process?
User: daily standup

Claude: When did this meeting occur?
User: yesterday

Claude: Should I tag the work items with a theme? (optional)
User: AI-Model-Automation-FY27

Claude: Clone source W-number? (optional, press Enter for default)
User: [Enter]

[Processing...]

Claude:
🔍 Found: Daily Standup - 2026-04-03
📄 Fetched transcript (342 lines)

🎯 Analysis Results:
   W-numbers: W-12345678, W-87654321
   Action items: 5
   Blockers: 2
   
📊 Your open work items: 15 found

🎯 Mapping:
   ✓ W-12345678 - Deployment config (mentioned in meeting)
   ✓ W-87654321 - Model serving (mentioned in meeting)
   
   Unmatched topics:
   ⚠ New performance testing framework
   ⚠ Database migration blocker
   
Proceed? [y/n]

User: y

📝 Updated 2 work items
➕ Created 2 work items:
   - W-99991001: Performance testing framework
   - W-99991002: Database migration blocker
   
🏷️ Tagged 4 work items with AI-Model-Automation-FY27

✅ Done! Summary: standup_2026-04-03_gus_sync.md
```

### Example 2: Sprint Planning

```
User: Process last week's sprint planning meeting and create work items

Claude: [Searching for "sprint planning" from last week...]

Found 2 meetings:
1. Sprint Planning - 2026-03-28 10:00 AM
2. Sprint Retrospective - 2026-03-29 2:00 PM

Which one? [1/2]

User: 1

[Processes and creates ~10 work items from planning discussion]
```

### Example 3: Specific Meeting with URL

```
User: Update GUS from this meeting:
https://docs.google.com/document/d/1ctLPHJteOW6hPxL8-TWNqx1rGEeGt2VZOg62rGvRZzQ

Claude: [Fetches directly, analyzes, and processes]
```

---

## Output

The skill generates a markdown summary file:

**`[MEETING_NAME]_[DATE]_gus_sync.md`**

Example content:

```markdown
# Meeting Sync Summary

**Meeting:** MLM daily sync
**Date:** 2026-04-03
**Transcript:** [Link](https://docs.google.com/document/d/...)

## Work Items Updated

### W-12345678: Deployment Configuration
**Status:** In Progress → In Progress
**Update:**
- Deployment to prod delayed due to S3 validation
- Configuration made static vs dynamic
- Successfully tested GPT20B in dev

[View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/...)

### W-87654321: Model Serving Performance
**Status:** New → New
**Update:**
- OpenSearch causing performance issues
- 4-day timeline extension needed
- Leeladhar investigating root cause

## Work Items Created

### W-99991234: ML Console UX Improvements
**Type:** User Story | **Status:** New
**Description:** Utkarsh Arora working on ML Console UX and performance testing
[View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/...)

### W-99991235: OpenSearch Performance Bug
**Type:** Bug | **Status:** New | **Priority:** P1
**Description:** Model library state management issues causing request expiration
[View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/...)

## Key Takeaways

**Decisions:**
- Use static configuration for model deployment
- Prioritize P1 bugs before E2E demo

**Blockers:**
- Einstein base/v2 weights expired
- S3 validation incomplete

**Action Items:**
- @Srividya: Consult Dan on perf testing
- @Anuja: Schedule deployment testing call
- @Gajendra: Fix expired weights issue

## Tags

All work items tagged with: **AI-Model-Automation-FY27**
```

---

## Configuration

The skill uses these defaults (edit `.claude/skills/meeting-to-gus.md` to customize):

```yaml
User email: raghav.tanaji@salesforce.com
Work item query limit: 30
Default clone source: Most recent from same sprint
GUS org: gus
Theme: (optional, prompted)
```

---

## Tips & Best Practices

### 1. Run After Every Important Meeting

Set up a routine:
```bash
# After daily standup
/meeting-to-gus

# After sprint planning  
/meeting-to-gus
```

### 2. Use Descriptive Meeting Names

When scheduling meetings, use consistent names:
- ✅ "MLM daily sync"
- ✅ "EMS India team Sync-up"
- ❌ "Meeting" (too generic)

### 3. Enable Gemini Recording

Ensure Google Meet has "Record meeting" + "Generate transcript" enabled so Gemini creates notes.

### 4. Review Before Confirming

The skill always shows a preview before making changes. Review carefully!

### 5. Pick Good Clone Sources

Use recent work items from the same sprint/team as clone source for accurate field values.

### 6. Theme Consistently

Use consistent theme names across sprints:
- `AI-Model-Automation-FY27`
- `Customer-Enablement-Q2`
- `Performance-Optimization-2026`

---

## Troubleshooting

### Meeting Not Found

**Problem:** "No meetings found matching criteria"

**Solutions:**
- Check meeting date is correct
- Try broader search: "last week" instead of specific date
- Wait a few hours if meeting just ended (Gemini needs time to generate transcript)
- Provide direct Google Doc URL

### GUS Auth Failed

**Problem:** "Please correct the following error(s): Authentication error"

**Solution:**
```bash
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

### Work Item Creation Failed

**Problem:** "FIELD_CUSTOM_VALIDATION_EXCEPTION"

**Solution:**
- Use a different clone source W-number
- Ensure clone source has all required fields populated
- Try using a recently created work item from your current sprint

### No W-Numbers Found

**Not a problem!** The skill will still:
- Create new work items for discussed topics
- Map topics to your existing work items by keyword matching

---

## Advanced Usage

### Batch Process Multiple Meetings

```bash
# Process all meetings from last week
/meeting-to-gus
# When prompted: "last week"
# Repeat for each meeting found
```

### Custom Mapping

If automatic mapping isn't accurate, you can:

1. Say "no" when asked to proceed
2. Manually note which topics should map to which work items
3. Re-run and provide specific W-numbers

### Export Only (No Updates)

Add `--dry-run` intent in your prompt:
```
Process MLM meeting but don't update anything, just show me the analysis
```

---

## Integration with Other Tools

### With Slack

After running the skill, share summary:
```bash
# Copy summary
cat MLM_daily_sync_2026-04-03_gus_sync.md | pbcopy

# Paste in Slack channel
```

### With Jira/Confluence

The generated markdown can be copied directly into Confluence pages or Jira tickets.

### With Git Commits

Reference the W-numbers in commits:
```bash
git commit -m "Fix deployment config (W-12345678)

See meeting notes: MLM_daily_sync_2026-04-03_gus_sync.md"
```

---

## Skill Location

**Skill file:** `.claude/skills/meeting-to-gus.md`

**Helper scripts:**
- `update_gus_from_transcript.py`
- `meet_to_gus.py` (standalone, limited functionality)

**Documentation:**
- `WORKFLOW.md` - Manual workflow guide
- `SKILL_USAGE.md` - This file
- `MLM_CREATED_WORK_ITEMS.md` - Example output

---

## Support

**Issues with the skill?**

1. Check skill is loaded: The trigger patterns should work
2. Verify GUS authentication: `sf org display --target-org gus`
3. Test Google access: Try searching for a meeting manually
4. Check Claude Code has MCP enabled

**Feature requests?**

Edit `.claude/skills/meeting-to-gus.md` and customize the workflow!

---

## Related Commands

```bash
# List all skills
/help

# View skill details
cat .claude/skills/meeting-to-gus.md

# Test GUS connection
sf data query --target-org gus --query "SELECT Name FROM ADM_Work__c LIMIT 1" --json

# Test Google Meet access
# (Ask Claude: "Search for my meetings from yesterday")
```
