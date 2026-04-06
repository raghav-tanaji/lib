# Quick Start: Google Meet to GUS

Get started in 3 minutes! 🚀

## Step 1: Verify Authentication

### Check GUS Access
```bash
sf org display --target-org gus
```

If this fails, authenticate:
```bash
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

### Check Google Workspace Access
Google authentication is handled through Claude Code's MCP. It should already be set up if you can use Claude Code.

## Step 2: Run Your First Sync (Dry Run)

Preview what would be updated **without making any changes**:

```bash
python meet_to_gus.py --days 3 --dry-run
```

This will:
- Search for meetings from the last 3 days
- Show which W-numbers were mentioned
- Preview the updates that would be made

## Step 3: Run for Real

Once you're happy with the preview:

```bash
python meet_to_gus.py --days 3
```

Done! Your GUS work items are now updated with meeting notes.

## Common Use Cases

### Daily Standup Updates
```bash
# Run after standup
python meet_to_gus.py --meeting "standup" --days 1
```

### Sprint Planning Notes
```bash
# Capture action items from sprint planning
python meet_to_gus.py --meeting "sprint planning" --days 7
```

### Specific Date Range
```bash
# Last week's meetings
python meet_to_gus.py --date-from 2026-03-28 --date-to 2026-04-04
```

## Upgrade to Enhanced Version

For better transcript analysis with Claude API:

```bash
# Install Claude SDK
pip install anthropic

# Set your API key
export ANTHROPIC_API_KEY=your-key-here

# Use enhanced version
python meet_to_gus_enhanced.py --days 7
```

The enhanced version automatically:
- Extracts action items with assignees
- Identifies blockers
- Categorizes updates by type
- Provides richer summaries

## Automate It

### Option 1: Daily Cron Job
```bash
# Add to crontab (run at 10 AM daily after standup)
crontab -e

# Add this line:
0 10 * * * cd /Users/raghav.tanaji/Desktop/gitrepos/learn-claude-code && python meet_to_gus.py --meeting "standup" --days 1
```

### Option 2: Claude Code Loop
In Claude Code terminal:
```bash
/loop 1d python meet_to_gus.py --meeting "standup" --days 1
```

## Tips

1. **Always dry-run first**: Use `--dry-run` to preview changes
2. **Start with specific meetings**: Use `--meeting "standup"` to narrow results
3. **Keep date ranges short**: Processing many meetings takes time
4. **Check W-number format**: Ensure transcripts mention "W-12345678" format
5. **Review updates**: Check GUS work items after running to verify updates look good

## Troubleshooting

**No meetings found?**
- Check date range is correct
- Try without `--meeting` filter first
- Verify meetings have Gemini transcripts enabled

**No W-numbers extracted?**
- Check transcript format in dry-run output
- Ensure W-numbers are mentioned as "W-12345678"
- Consider using enhanced version with Claude API

**GUS update failed?**
- Verify authentication: `sf org display --target-org gus`
- Check you have edit permissions on the work item
- Look for error details in the output

## Next Steps

- Read [MEET_TO_GUS_README.md](./MEET_TO_GUS_README.md) for full documentation
- Customize `format_update_for_gus()` for your team's format
- Set up automated runs for your common meetings
- Explore the enhanced version for better analysis

## Need Help?

- Check full docs: `cat MEET_TO_GUS_README.md`
- View script options: `python meet_to_gus.py --help`
- GUS CLI help: Use `/skills/sfcli:gus` in Claude Code
