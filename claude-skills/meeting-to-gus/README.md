# Meeting to GUS - Complete Automation Solution

Automatically process Google Meet transcripts and sync with GUS work items.

## 🎯 Overview

This solution automates the entire workflow of:
1. Fetching meeting transcripts from Google Meet
2. Analyzing content (W-numbers, action items, blockers)
3. Mapping to your team's work items
4. Updating existing work items with meeting notes
5. Creating new work items for untracked topics
6. Tagging with themes for sprint planning

## 📦 What's Included

### 1. Claude Code Skill (Recommended)
**File:** `.claude/skills/meeting-to-gus.md`

The main automation - just say `/meeting-to-gus` and answer a few questions.

**Features:**
- ✅ Interactive prompts
- ✅ Automatic topic mapping
- ✅ Confirmation before updates
- ✅ Full GUS integration
- ✅ Theme tagging
- ✅ Summary reports

**Usage:**
```bash
/meeting-to-gus
```
Or naturally:
```
Process the MLM meeting from yesterday and update work items
```

### 2. Standalone Scripts

#### `meet_to_gus.py`
Original Python script (limited - MCP not accessible from external scripts)

#### `update_gus_from_transcript.py`  
Helper script for manual GUS updates:
```bash
python3 update_gus_from_transcript.py W-12345678 "Update text"
```

#### `meet_to_gus_enhanced.py`
Enhanced version with Claude API integration (requires ANTHROPIC_API_KEY)

### 3. Documentation

| File | Purpose |
|------|---------|
| `SKILL_USAGE.md` | Complete skill usage guide |
| `WORKFLOW.md` | Manual workflow documentation |
| `QUICKSTART.md` | 3-minute getting started guide |
| `MEET_TO_GUS_README.md` | Original script documentation |
| `MLM_CREATED_WORK_ITEMS.md` | Example output |

## 🚀 Quick Start

### Prerequisites

1. **GUS Authentication**
   ```bash
   sf org login web --instance-url https://gus.my.salesforce.com --alias gus
   ```

2. **Google Workspace Access**  
   Already configured through Claude Code MCP

3. **Claude Code**  
   You're already using it! Skills work automatically.

### First Run

1. **Say the magic words:**
   ```
   /meeting-to-gus
   ```

2. **Answer the prompts:**
   - Meeting name: `MLM daily sync`
   - Date: `yesterday`
   - Clone source: `[Enter for default]`
   - Theme: `AI-Model-Automation-FY27`

3. **Review and confirm** the mapping

4. **Done!** Work items updated and created.

## 📊 Example Output

```
🔍 Searching for "MLM daily sync" from yesterday...
   ✓ Found: MLM daily sync - 2026-04-03

📄 Fetching transcript...
   ✓ Retrieved 342 lines

🔍 Analyzing content...
   ✓ Found 0 W-numbers explicitly mentioned
   ✓ Extracted 5 action items
   ✓ Identified 3 blockers

📊 Querying your work items...
   ✓ Found 20 open work items

🎯 Mapping topics to work items...
   
   Matched:
   ✓ W-18264284 - Deployment config (Medium confidence)
   
   Unmatched:
   ⚠ ML Console UX improvements
   ⚠ Model Library state management
   ⚠ Einstein base/v2 expired weights
   ⚠ End-to-End Flow Demo
   
   Proceed with updates? [y/n]

User: y

📝 Updated 1 work item
➕ Created 4 work items:
   ✓ W-21898155 - ML Console UX
   ✓ W-21898159 - Model Library State Management
   ✓ W-21898163 - Expired Weights Bug
   ✓ W-21898165 - E2E Flow Demo
   
🏷️ Tagged 5 work items with AI-Model-Automation-FY27

✅ Complete! Summary: MLM_daily_sync_2026-04-03_gus_sync.md
```

## 🎨 Features

### Intelligent Topic Mapping

The skill automatically maps meeting topics to work items using:
- **Direct W-number mentions** (W-12345678)
- **Keyword matching** (deployment, configuration, model serving)
- **Context analysis** (bug vs feature discussion)

### Bullet-Point Updates

Work items are updated with clean, structured notes:

```markdown
---

## Meeting Update - 2026-04-03
**Meeting:** MLM daily sync

**Discussion:**
- Configuration made static vs dynamic
- GPT20B successfully tested in dev
- S3 validation blocking commission

**Blockers:**
- 4-day timeline extension needed
- OpenSearch performance issues

**Action Items:**
- @Anuja: Schedule deployment testing
- @Srividya: Consult Dan on perf testing

---
*Auto-generated from MLM daily sync*
```

### Smart Work Item Creation

For unmatched topics, new work items are created by:
1. Cloning an existing work item (gets all required fields)
2. Updating Subject and Details with topic info
3. Setting Status to "New"
4. Tagging with provided theme

### Summary Reports

Every run generates a markdown summary with:
- Meeting info and transcript link
- Updated work items (with GUS links)
- Created work items (with GUS links)
- Key decisions and action items
- Identified blockers

## 🔧 Configuration

### Change Default User Email

Edit `.claude/skills/meeting-to-gus.md`:

```yaml
# Line 72
WHERE Assignee__r.Email = 'your.email@salesforce.com'
```

### Customize Work Item Format

Edit the update template in Step 5 of the skill file.

### Adjust Query Limits

```yaml
# Line 75 - default is 30
LIMIT 50  # Increase to check more work items
```

## 📝 Usage Patterns

### Daily Routine

After daily standup:
```bash
/meeting-to-gus
# Meeting: "standup" 
# Date: "today"
```

### Weekly Review

After sprint planning:
```bash
/meeting-to-gus
# Meeting: "sprint planning"
# Date: "last week"
```

### Ad-hoc Meetings

For specific technical discussions:
```bash
Process the architecture review meeting from yesterday
```

### Batch Processing

Process multiple meetings:
```bash
# Run skill multiple times for different meetings
/meeting-to-gus  # For standup
/meeting-to-gus  # For planning
/meeting-to-gus  # For retrospective
```

## 🐛 Troubleshooting

### Skill Not Found

**Solution:** Skills are loaded automatically. Just use the trigger patterns:
- `/meeting-to-gus`
- "process meeting"
- "update gus from meeting"

### Meeting Not Found

**Solutions:**
1. Wait a few hours after meeting (Gemini needs time to generate transcript)
2. Try broader date range: "last week" instead of specific date
3. Provide direct Google Doc URL
4. Check meeting had recording enabled

### GUS Update Failed

**Solutions:**
1. Re-authenticate: `sf org login web --instance-url https://gus.my.salesforce.com --alias gus`
2. Check you have edit permissions on work items
3. Verify work item exists and is not closed

### Work Item Creation Failed

**Solutions:**
1. Use a different clone source (recent work item from your sprint)
2. Ensure clone source has all required fields populated
3. Check Product Tag and Sprint are valid

## 📚 Documentation

| Guide | Description |
|-------|-------------|
| [SKILL_USAGE.md](./SKILL_USAGE.md) | Complete skill usage guide with examples |
| [WORKFLOW.md](./WORKFLOW.md) | Manual workflow for understanding the process |
| [QUICKSTART.md](./QUICKSTART.md) | 3-minute getting started |
| [MLM_CREATED_WORK_ITEMS.md](./MLM_CREATED_WORK_ITEMS.md) | Real example output |

## 🎯 Best Practices

1. **Run after every important meeting** to keep work items current
2. **Use consistent meeting names** for easier searching
3. **Enable Gemini recording** on Google Meet
4. **Review mapping before confirming** to ensure accuracy
5. **Use descriptive theme tags** for better sprint tracking
6. **Keep clone source updated** - use recent work items from current sprint

## 🔮 Future Enhancements

- [ ] Multi-user support (update team members' work items)
- [ ] Slack integration (post summary to channel)
- [ ] Automatic assignee detection from @mentions
- [ ] Support for Zoom/Teams transcripts
- [ ] AI-powered topic categorization
- [ ] Link detection (PRs, docs, Slack threads)
- [ ] Automated sprint assignment

## 🤝 Contributing

Found a bug or have an idea? Edit the skill file:

```bash
code .claude/skills/meeting-to-gus.md
```

## 📄 License

Internal use only - Salesforce AI Platform Team

---

## 🎓 How It Works

```mermaid
graph TD
    A[User invokes skill] --> B[Prompt for meeting info]
    B --> C[Search Google Meet transcript]
    C --> D[Fetch transcript content]
    D --> E[Analyze with regex + patterns]
    E --> F[Query GUS work items]
    F --> G[Map topics to work items]
    G --> H{User confirms?}
    H -->|Yes| I[Update matched work items]
    I --> J[Create new work items]
    J --> K[Tag with theme]
    K --> L[Generate summary]
    L --> M[Done!]
    H -->|No| N[Show details and ask again]
    N --> H
```

---

## ✨ Credits

Created during the April 2026 sprint to automate meeting-to-GUS workflow.

**Original workflow by:** Raghav Tanaji  
**Automated by:** Claude Code + MCP Integration  
**Tested with:** MLM daily sync, EMS India team meetings

---

## 🚦 Status

✅ **Production Ready**

- Tested with multiple meeting types
- Successfully created 4 work items in GUS
- Theme tagging working
- Summary generation complete

**Last Updated:** April 4, 2026
