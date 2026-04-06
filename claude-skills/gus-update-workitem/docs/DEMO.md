# Demo Recording Guide - GUS Work Item Updater

This guide will help you record a professional 2-3 minute demo showcasing the skill.

## 🎬 Demo Script

### Part 1: The Problem (30 seconds)

**Show:** A typical GUS work item with messy, unformatted description

**Say:**
> "We've all been there - you need to update a work item in GUS after a meeting.
> You have all these notes, but formatting them properly takes forever.
> Look at this description - it's hard to scan, no clear action items, and dates
> are all relative."

**Action:**
1. Open GUS work item with poor formatting
2. Scroll through messy description
3. Point out issues: no dates, no action items, hard to read

---

### Part 2: The Solution (90 seconds)

**Show:** Using Claude Code to update a work item

**Say:**
> "With this Claude Code skill, I just tell Claude what happened in natural language."

**Action:**
1. Open Claude Code
2. Type naturally (use one of the sample updates below)
3. Watch Claude process
4. Show the formatted confirmation output
5. Open GUS and show the beautifully formatted update

**Sample Update to Use:**
```
W-21849566: Had checkpoint meeting with Stefan and Amit today. Deletion is blocked
by fit test failure. Need model store fix first. Team agreed to mark steps complete
and let Model Serving Team clean non-Model Store artifacts. Follow-up Friday,
start removal Monday.
```

**What to Show:**
- Claude processing the request
- The formatted confirmation with bullet points
- Action items with specific dates
- The GUS link
- Open GUS to show the actual formatted description

---

### Part 3: Key Features (30 seconds)

**Show:** Side-by-side comparison

**Say:**
> "Notice what it did:
> - Converted 'today' to the actual date
> - Turned rambling notes into sharp bullets
> - Extracted action items with specific ETAs
> - Formatted everything perfectly for GUS
>
> This saves me about 5 minutes every time I update a work item."

**Action:**
Show split screen or quick cuts between:
- Left: Your original verbose input
- Right: Claude's sharp formatted output

---

### Part 4: Setup (10 seconds)

**Show:** Quick terminal view

**Say:**
> "Setup takes 2 minutes. Clone the repo, authenticate with GUS, and you're done."

**Action:**
Show the setup commands (don't run them, just show):
```bash
cd ~/.claude/skills
git clone [repo-url] gus-update-workitem
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

---

## 🎥 Recording Setup

### Tools Needed

**Option A: Mac (Recommended)**
- QuickTime Player (built-in)
- iMovie (built-in) for editing

**Option B: Cross-platform**
- [OBS Studio](https://obsproject.com/) (free)
- [Loom](https://www.loom.com/) (easy, includes webcam)

### Recording Settings

- **Resolution:** 1920x1080 (1080p)
- **Frame Rate:** 30fps
- **Audio:** Use a good microphone (AirPods work fine)
- **Zoom:** Zoom in to 125-150% so text is readable

### Environment Setup

**Before Recording:**
1. Close unnecessary apps
2. Clear desktop (or use clean background)
3. Disable notifications (Do Not Disturb mode)
4. Prepare browser tabs:
   - Claude Code
   - GUS work item (before)
   - GUS work item (after)
5. Have script/notes visible on second monitor

## 📝 Sample Updates for Demo

### Option 1: Meeting Notes (Recommended for Demo)
```
W-21849566: Had checkpoint meeting with Stefan and Amit today.
The deletion is currently blocked because of an ongoing fit test failure.
We agreed we need the Model Store fix first. Will start removal after
Friday meeting, tentatively Monday.
```

### Option 2: Status Update
```
W-21778296: Budget approved by finance team. Kannan gave go-ahead
in Slack. Coordinating with SRE team. Deployment scheduled for Friday
morning.
```

### Option 3: Quick Update
```
Update deployment work item: Testing completed yesterday. Found 2 minor
issues but not blockers. Production rollout tomorrow morning.
```

## 🎬 Recording Steps

### Using QuickTime (Mac)

1. **Start Recording**
   ```
   Open QuickTime → File → New Screen Recording
   Click red button → Select "Built-in Microphone"
   Click anywhere to start
   ```

2. **Record Demo** (follow script above)

3. **Stop Recording**
   ```
   Click stop button in menu bar
   File → Save (save to Desktop)
   ```

### Using OBS Studio

1. **Setup**
   - Add Display Capture source
   - Add Audio Input Capture (microphone)
   - Settings → Output → Recording Quality: High

2. **Record**
   - Click "Start Recording"
   - Follow script
   - Click "Stop Recording"

3. **Output**
   - Videos saved to ~/Videos

### Using Loom

1. **Install Loom** from [loom.com](https://www.loom.com/)
2. **Click Loom icon** → Screen + Cam
3. **Select area** → Start Recording
4. **Follow script**
5. **Stop** → Auto-uploads and provides link

## ✂️ Editing Tips

### Quick Edits (iMovie/QuickTime)

1. **Trim ends:** Remove awkward starts/stops
2. **Speed up:** Speed up waiting parts (1.5x-2x)
3. **Add text:** Overlay key points
   - "Sharp Bullet Points"
   - "Automatic Action Items"
   - "Smart Date Conversion"
4. **Add music:** Subtle background music (optional)

### Text Overlays to Add

At key moments, overlay text:
- "Verbose Input" (when showing your text)
- "Claude Processing..." (during wait)
- "Sharp Bullets + Action Items" (when showing output)
- "Saves ~5 minutes per update"

## 📤 Publishing

### Option 1: Loom (Easiest)
- Auto-hosts video
- Get shareable link
- Embed in README or Slack

### Option 2: YouTube (Unlisted)
- Upload as "Unlisted" (not public, not private)
- Add to README as embed
- Add to Confluence/Wiki

### Option 3: Confluence/Wiki
- Upload directly
- Embed in team page

### Option 4: Slack
- Upload to Slack files
- Pin to channel
- Reference in announcements

## 🎯 Quality Checklist

Before sharing, verify:

- [ ] Audio is clear (no background noise)
- [ ] Text is readable (zoom in enough)
- [ ] Total length: 2-3 minutes
- [ ] Shows problem → solution → result
- [ ] Demonstrates actual functionality
- [ ] Setup instructions included
- [ ] No sensitive information visible
- [ ] No personal/confidential work items shown
- [ ] Video plays smoothly

## 📊 What Makes a Good Demo

**Do:**
✅ Use a real (but safe) work item
✅ Show actual typing in Claude
✅ Display the formatted output clearly
✅ Open GUS to show the result
✅ Speak clearly and at moderate pace
✅ Highlight time savings

**Don't:**
❌ Rush through steps
❌ Skip showing the actual output
❌ Use tiny text/small window
❌ Show sensitive work items
❌ Go over 3 minutes
❌ Include errors/retries (edit them out)

## 🔗 Final Steps

After recording:

1. **Upload** to hosting platform
2. **Update README.md** with video link
3. **Share link** in team Slack
4. **Add to Confluence** team page
5. **Pin** in relevant channels

## 📝 Video Description Template

Use this when uploading:

```
GUS Work Item Auto-Formatter Demo

Transform verbose GUS updates into sharp, actionable bullet points with
automatic action items and ETAs.

Features:
• Sharp, crisp bullet points
• Automatic action item extraction
• Smart date conversion
• Perfect HTML formatting
• Instant preview

Setup: https://github.com/YOUR_ORG/claude-gus-skill

Time saved: ~5 minutes per update
```

## 🎤 Voice-Over Script (Full Text)

If you want to record voice-over separately:

```
[0:00-0:10] Opening
"We've all been there - updating GUS work items after meetings. Your notes are
messy, formatting takes forever, and action items get lost."

[0:10-0:20] Problem
"Look at this typical GUS description. It's hard to scan, dates are relative,
and there are no clear next steps."

[0:20-0:40] Solution Introduction
"With this Claude Code skill, I just tell Claude what happened in natural language.
Let me show you."

[0:40-1:30] Demo
"I had a checkpoint meeting with Stefan and Amit. The deletion is blocked by a
fit test failure. We need the model store fix first. Follow-up Friday, start
removal Monday."

[1:30-1:50] Result
"Claude automatically converted this to sharp bullet points, extracted action
items with specific dates, and formatted everything perfectly for GUS."

[1:50-2:10] Comparison
"Notice: 'today' became the actual date, rambling notes became crisp bullets,
and action items have clear ETAs and owners."

[2:10-2:30] Benefits
"This saves me about 5 minutes every time. Setup takes 2 minutes - clone the
repo, authenticate with GUS, and you're done."

[2:30-2:40] Closing
"Check out the repo for setup instructions and examples. Happy updating!"
```

---

**Ready to record? Go for it! 🎬**

Questions? Reach out in Slack or create an issue in the repo.
