---
name: meeting-to-gus
description: Process Google Meet transcripts and automatically update/create GUS work items
trigger_patterns:
  - "process meeting"
  - "update gus from meeting"
  - "sync meeting to gus"
  - "meeting to work items"
---

# Meeting to GUS Work Items - Automated Workflow

Process Google Meet transcripts and automatically update existing GUS work items or create new ones based on meeting discussions.

## What This Skill Does

1. **Searches** for Google Meet transcript by meeting name and date
2. **Analyzes** transcript to extract:
   - W-numbers mentioned
   - Action items and decisions
   - Blockers and technical issues
   - Status updates
3. **Maps** meeting topics to your team's open work items
4. **Updates** matched work items with meeting notes (bullet points)
5. **Creates** new work items for unmatched topics (by cloning existing work item)
6. **Tags** work items with theme (optional)

## Inputs Required

When invoked, ask the user for:

1. **Meeting subject/name** (e.g., "MLM daily sync", "EMS India team Sync-up", "standup")
2. **Date or date range** (e.g., "yesterday", "last Friday", "April 3", "last week")
3. **Clone source W-number** (optional - defaults to recent work item from same sprint)
4. **Theme tag** (optional - e.g., "AI-Model-Automation-FY27")

## Step-by-Step Workflow

### Step 1: Find Meeting Transcript

Use `mcp__plugin_google_google__meeting_notes_search` or `mcp__plugin_google_google__docs_search` to find the meeting:

```
- If exact date known: search with date range
- If "yesterday" or "last Friday": calculate date
- Search by meeting name keywords
```

If multiple meetings found, show list and ask user which one.

### Step 2: Fetch and Analyze Transcript

Use `mcp__plugin_google_google__docs_get` to fetch the full transcript.

Extract:
- **W-numbers**: Regex pattern `\bW-\d{8,}\b`
- **Action items**: Look for "@mentions", "TODO", "action item", "next steps"
- **Decisions**: "decided", "agreed", "will", "going to"
- **Blockers**: "blocked", "blocker", "waiting on", "dependency"
- **Status updates**: Progress mentions on projects/features
- **Technical issues**: Bugs, errors, failures discussed

### Step 3: Query User's Team Work Items

Query GUS for assignee's open work items:

```bash
sf data query --target-org gus --query "
SELECT Id, Name, Subject__c, Status__c, Type__c, 
       Details__c, Sprint__c, Product_Tag__c
FROM ADM_Work__c
WHERE Assignee__r.Email = 'raghav.tanaji@salesforce.com'
  AND Status__c IN ('New','In Progress','Waiting','Triaged','Ready for Review')
ORDER BY LastModifiedDate DESC
LIMIT 30
" --json
```

### Step 4: Map Meeting Topics to Work Items

For each W-number mentioned:
- Direct match: Update that specific work item

For topics without W-numbers:
- Use keyword matching against work item subjects
- Look for related terms (model names, feature names, component names)
- Categorize by topic: bugs, deployment, configuration, performance, etc.

Show mapping results:
```
Matched Work Items:
  W-12345678 - Deployment configuration (High confidence)
  W-87654321 - Model serving (Medium confidence)

Unmatched Topics:
  - ML Console UX improvements
  - OpenSearch performance issues
  - Expired model weights bug
```

Ask user to confirm mapping before proceeding.

### Step 5: Update Matched Work Items

For each matched work item, append meeting notes:

```markdown
---

## Meeting Update - [DATE]
**Meeting:** [MEETING NAME]

**Discussion:**
- Point 1 about this work item
- Point 2 with details
- Point 3 with @mentions

**Action Items:**
- @Person: Do X by Y date
- @Person: Follow up on Z

**Blockers:**
- Blocker description (if any)

---
*Auto-generated from [Meeting Name] on [Date]*
```

Use the helper script:
```bash
python3 update_gus_from_transcript.py W-12345678 "[formatted update]"
```

Or update directly via sf CLI:
```bash
sf data update record --target-org gus --sobject ADM_Work__c \
  --where "Name='W-12345678'" \
  --values "Details__c=\"[appended text]\"" --json
```

### Step 6: Create New Work Items for Unmatched Topics

For each unmatched topic:

1. **Select clone source**: Use provided W-number OR find recent User Story work item from same sprint
   
   **IMPORTANT:** Only clone from User Story work items, never from Bugs.
   
   If user provides a W-number, verify it's a User Story:
   ```bash
   sf data query --target-org gus --query "
   SELECT Id, Name, Type__c FROM ADM_Work__c WHERE Name='[W-NUMBER]'
   " --json
   ```
   
   If Type__c is 'Bug', reject it and find a User Story instead:
   ```bash
   sf data query --target-org gus --query "
   SELECT Id, Name, Subject__c, Sprint__c FROM ADM_Work__c 
   WHERE Assignee__r.Email = 'raghav.tanaji@salesforce.com'
     AND Type__c = 'User Story'
     AND Status__c IN ('New','In Progress','Waiting','Triaged','Ready for Review')
   ORDER BY LastModifiedDate DESC
   LIMIT 1
   " --json
   ```

2. **Query clone source** to get field values (must be User Story):
   ```bash
   sf data query --target-org gus --query "
   SELECT Product_Tag__c, Sprint__c, Found_In_Build__c, 
          Frequency__c, Impact__c, Type__c
   FROM ADM_Work__c 
   WHERE Name='[CLONE_SOURCE]' AND Type__c = 'User Story'
   " --json
   ```

3. **All new work items created as User Story**:
   - Always use Type__c='User Story' for newly created work items
   - Meeting-based work items should track features, improvements, research, and PoCs
   - Never create Bug work items from meeting notes

4. **Create work item**:
   ```bash
   sf data create record --target-org gus --sobject ADM_Work__c --values "
   Type__c='User Story'
   Subject__c='[Generated from topic]'
   Product_Tag__c='[from clone source]'
   Sprint__c='[from clone source]'
   Status__c='New'
   Found_In_Build__c='[from clone source]'
   Frequency__c='[from clone source]'
   Impact__c='[from clone source]'
   Details__c='<p><strong>From [Meeting] - [Date]</strong></p>[Topic details]'
   " --json
   ```

5. **Track created W-numbers** for summary

### Step 7: Tag with Theme (Optional)

If theme provided:

1. Find theme ID:
   ```bash
   sf data query --target-org gus --query "
   SELECT Id FROM ADM_Theme__c WHERE Name='[THEME_NAME]'
   " --json
   ```

2. Update all work items (matched + created):
   ```bash
   sf data update record --target-org gus --sobject ADM_Work__c \
     --where "Name='W-12345678'" \
     --values "Theme__c='[THEME_ID]'" --json
   ```

### Step 8: Generate Summary Report

Create a summary markdown file with:

- Meeting info (name, date, link to transcript)
- Work items updated (with links)
- Work items created (with links)
- Key topics discussed
- Action items extracted
- Blockers identified

Save to: `[MEETING_NAME]_[DATE]_gus_sync.md`

## Output Format

Show progress as you work:

```
🔍 Searching for "[MEETING]" from [DATE]...
   ✓ Found: [Meeting Title] - [Date]

📄 Fetching transcript...
   ✓ Retrieved [N] paragraphs

🔍 Analyzing content...
   ✓ Found [N] W-numbers: W-123, W-456
   ✓ Extracted [N] action items
   ✓ Identified [N] blockers

📊 Querying your work items...
   ✓ Found [N] open work items

🎯 Mapping topics to work items...
   
   Matched:
   ✓ W-12345678 - Deployment config (High confidence)
   
   Unmatched:
   ⚠ ML Console UX improvements
   ⚠ OpenSearch performance
   
   Proceed with updates? [y/n]

📝 Updating work items...
   ✓ W-12345678 updated
   
➕ Creating new work items...
   ✓ W-99999991 created - ML Console UX
   ✓ W-99999992 created - OpenSearch performance
   
🏷️  Tagging with theme...
   ✓ All [N] work items tagged

✅ Complete! Summary: meeting_sync_[DATE].md
```

## Error Handling

- **Meeting not found**: Ask user to provide date range or meeting URL directly
- **No W-numbers found**: Still create unmatched topics as new work items
- **GUS auth fails**: Provide re-auth command
- **Clone source not found**: Ask user for alternative W-number
- **Clone source is a Bug**: Reject it, inform user, auto-find a User Story from same sprint instead
- **Theme not found**: Skip theme tagging, continue with other steps

## Example Usage

```
User: /meeting-to-gus
Claude: What meeting would you like to process?
User: MLM daily sync from last Thursday
Claude: Which theme should I tag the work items with? (optional)
User: AI-Model-Automation-FY27
Claude: Should I use a specific work item to clone from? (optional, press Enter to use default)
User: W-21601063

[Executes workflow...]

Claude: 
✅ Complete!

Updated Work Items:
- W-12345678: Deployment configuration
  https://gus.lightning.force.com/lightning/r/ADM_Work__c/...

Created Work Items:
- W-99991234: ML Console UX improvements
- W-99991235: OpenSearch performance bug
- W-99991236: Expired weights issue
  
All 5 work items tagged with: AI-Model-Automation-FY27

Summary saved to: MLM_daily_sync_2026-04-03_gus_sync.md
```

## Important Notes

### User Context

- Default assignee email: `raghav.tanaji@salesforce.com`
- If processing for other team members, ask for their email

### GUS Field Requirements

When creating work items, these fields are REQUIRED:
- `Product_Tag__c` (lookup)
- `Sprint__c` (lookup)
- `Found_In_Build__c` (lookup)
- `Frequency__c` (lookup - for Priority calculation)
- `Impact__c` (lookup - for Priority calculation)
- `Type__c` - **ALWAYS set to 'User Story'**

**CRITICAL:** Always clone from an existing **User Story** work item to get these values.
- **Never clone from Bug work items**
- If user provides a Bug W-number, reject it and find a User Story instead
- All meeting-derived work items should be User Stories

### Meeting Link Formats

Support different input formats:
- Meeting name: "MLM daily sync"
- Date relative: "yesterday", "last Friday", "April 3"
- Direct Google Doc URL: "https://docs.google.com/document/d/..."
- Calendar event: Parse from calendar if date provided

### Performance

- Limit work item queries to 30 most recent
- Use parallel Bash calls where possible
- Show progress indicators for long operations

### Dry Run Mode

Always show mapping preview and ask for confirmation before:
- Updating existing work items
- Creating new work items
- Applying theme tags

This prevents accidental updates and gives user control.

## Dependencies

Required tools:
- `mcp__plugin_google_google__meeting_notes_search`
- `mcp__plugin_google_google__docs_search`
- `mcp__plugin_google_google__docs_get`
- `sf` CLI (Salesforce CLI) authenticated with GUS org
- `Bash` tool for sf commands
- Helper script: `update_gus_from_transcript.py` (optional)

## Related Files

- `meet_to_gus.py` - Standalone script version (limited, MCP not accessible)
- `update_gus_from_transcript.py` - Helper for GUS updates
- `WORKFLOW.md` - Manual workflow documentation
- `MLM_CREATED_WORK_ITEMS.md` - Example output

## Troubleshooting

**"Meeting not found"**
- Try broader date range: `--date-from 2026-04-01 --date-to 2026-04-07`
- Search by keywords instead of exact name
- Check if Gemini notes were generated (may take hours after meeting)

**"FIELD_CUSTOM_VALIDATION_EXCEPTION"**
- Clone source work item is missing required fields
- Try different clone source from same sprint/team

**"Clone source is a Bug work item"**
- Reject the provided W-number and inform user
- Automatically find a User Story work item from the same sprint
- Explain: "W-XXXXX is a Bug. Only User Story work items can be cloned for meeting-derived work items."
- Suggest alternative: Use the auto-selected User Story instead

**"Permission denied" on GUS**
- Re-authenticate: `sf org login web --instance-url https://gus.my.salesforce.com --alias gus`
- Check you have edit permissions on work items

## Future Enhancements

- [ ] Support for multiple meeting attendees (update their work items too)
- [ ] Integration with Slack for notifications
- [ ] Support for non-Google Meet platforms (Zoom, Teams)
- [ ] AI-powered topic categorization for better mapping
- [ ] Automated assignee detection from @mentions in transcript
- [ ] Link detection for PRs, docs, and other resources
- [ ] Automatic sprint assignment based on dates
