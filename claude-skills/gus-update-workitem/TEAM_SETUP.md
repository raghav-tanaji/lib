# GUS Work Item Update - Team Setup Guide

Quick setup guide for team members to start using the GUS work item update skill.

## 🎯 What This Does

Automatically transforms your verbose work item updates into:
- Sharp, crisp bullet points
- Action items with ETAs
- Properly formatted HTML for GUS
- Absolute dates (no "today", "tomorrow", etc.)

## ⚡ Quick Setup (2 minutes)

### Step 1: Install the Skill

Choose one method:

**Option A: From Package (Recommended)**
```bash
cd ~/.claude/skills
tar -xzf gus-update-workitem.tar.gz
```

**Option B: Manual Copy**
```bash
mkdir -p ~/.claude/skills/gus-update-workitem
# Copy the three files into this directory:
# - SKILL.md
# - examples.md
# - README.md
```

### Step 2: Authenticate with GUS

```bash
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

That's it! You're ready to use it.

## 🚀 How to Use

Just talk to Claude naturally about any work item update:

```
W-21778296: Budget approved. Kannan gave go-ahead. Deploy Friday.
```

```
Update chinese model work: Meeting today with Stefan. Blocked by fit test.
```

```
Add to deployment item: Testing done. Production rollout tomorrow.
```

Claude will:
1. Find the work item
2. Convert your notes to sharp bullets
3. Extract action items with ETAs
4. Update GUS with perfect formatting
5. Confirm with a link

## 📝 Examples

### Before (Your Input):
```
W-21849566: Had checkpoint meeting with Stefan and Amit today.
The deletion is currently blocked because of an ongoing fit test failure.
We agreed we need the Model Store fix first. Will start removal after
Friday meeting, tentatively Monday.
```

### After (What Gets Added to GUS):
```
2nd April 2026: Checkpoint Meeting with @Stefan Eberl / @Amit Gupta
• Blocked: Fit test failure preventing model store removal
• Prerequisite: Model Store fix deployment required

Next Actions:
• Follow-up meeting - ETA: 4th April 2026 (Friday)
• Begin model removal - ETA: 6th April 2026 (Monday, tentative)
```

## 🎨 Input Formats Supported

All of these work:

```
W-12345678: Your update here
```

```
Update "search term" work item: Your update here
```

```
Add to the model deployment work item that testing is complete
```

## 🔑 Key Features

✅ **Zero manual formatting** - Just speak naturally
✅ **Smart date conversion** - "tomorrow" → "3rd April 2026"
✅ **Action extraction** - Automatically identifies next steps
✅ **ETA tracking** - Asks for ETAs if not provided
✅ **Status updates** - Interactive status change confirmation
✅ **Blocker highlighting** - Special formatting for blockers

## 💡 Pro Tips

1. **Be verbose in your input** - Claude will make it crisp
2. **Mention people with @** - They'll be tagged properly
3. **Use relative dates** - "Monday", "next week" (Claude converts them)
4. **Include context** - Claude extracts the important parts
5. **Don't worry about formatting** - That's automatic

## 🆘 Troubleshooting

### "No authorization information found for gus"
Run: `sf org login web --instance-url https://gus.my.salesforce.com --alias gus`

### "Work item not found"
- Check the W-number is correct
- Make sure you have access to the work item
- Try searching by subject instead

### "Multiple work items found"
Claude will show you a list - just select the right one

## 📖 More Information

- See `README.md` for full feature list
- See `examples.md` for 8 detailed examples
- See `SKILL.md` for complete processing guide

## 🤝 Getting Help

If you run into issues:
1. Check your GUS authentication
2. Review the examples in `examples.md`
3. Ask in the team channel
4. Tag me for help

## 🎯 Success Checklist

- [ ] Skill files copied to `~/.claude/skills/gus-update-workitem/`
- [ ] GUS authentication completed (`sf org login web`)
- [ ] Tried one test update
- [ ] Verified update appeared in GUS
- [ ] Bookmarked this guide for reference

---

**Ready to go!** Just tell Claude about any work item update and watch the magic happen. 🚀
