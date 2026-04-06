# GUS Work Item Update Skill

A comprehensive skill for updating GUS work items with **sharp, crisp bullet points**, **action items**, **ETAs**, and status changes.

## Key Features

✨ **Sharp Bullet Points** - Automatically converts verbose descriptions into concise, actionable bullets
📋 **Action Item Extraction** - Identifies and creates "Next Actions" section with clear ETAs
📅 **Smart Date Conversion** - "today", "Monday", "next week" → Absolute dates
🎯 **Status Updates** - Interactive status selection with confirmation
🔗 **Link Formatting** - Clean HTML formatting for resources
✅ **Verification** - Confirms updates with GUS links

## Usage

Just tell me about any work item update naturally. I'll handle the rest!

### Simple Examples

```
W-21778296: Budget approved by finance. Kannan gave go-ahead. Deploy Friday.
```

```
Update chinese model work: Meeting today with Stefan. Blocked by fit test. Start removal Monday.
```

```
Add to deployment item: Testing done. Found 2 minor issues. Production rollout tomorrow.
```

## What I Do Automatically

### 1. Convert Verbose → Sharp Bullets

**You say:**
_"We had a discussion with the team and it was decided that we need to wait for the model store fix"_

**I write:**
• Blocked: Awaiting model store fix deployment

### 2. Extract Action Items with ETAs

**You mention:**
_"Will start removal after Friday meeting, tentatively Monday"_

**I create:**
```
Next Actions:
• Follow-up meeting - ETA: 4th April 2026 (Friday)
• Begin model removal - ETA: 6th April 2026 (Monday, tentative)
```

### 3. Convert All Dates

- "today" → "2nd April 2026"
- "tomorrow" → "3rd April 2026"
- "Monday" → "6th April 2026"
- "end of week" → "6th April 2026"
- "next month" → "May 2026"

## Output Format

Every update includes:

```html
<strong>[DATE]: [Title]</strong>
• Sharp bullet point 1
• Sharp bullet point 2
• Sharp bullet point 3

Next Actions:
• Action item 1 - ETA: [Date]
• Action item 2 - Owner: @Person, ETA: [Date]
```

## Real Example

**Your Input:**
```
W-21849566: Had checkpoint meeting with Stefan and Amit today.
The deletion is currently blocked because of an ongoing fit test failure.
We agreed that we need the Model Store fix first. Full removal will
only start after we can test removing a model from both SageMaker and
the model store. The team agreed to let Model Serving Team clean out
non-Model Store artifacts while we wait. We'll start removing models
after a follow-up meeting on Friday, tentatively planning for Monday.
```

**My Output:**
```html
2nd April 2026: Checkpoint Meeting with @Stefan Eberl / @Amit Gupta
• Blocked: Fit test failure preventing model store removal
• Prerequisite: Model Store fix deployment required
• Test required: Successful removal from SageMaker + model store
• Approved: Model Serving Team to clean non-Model Store artifacts
• Removal steps marked complete/not applicable during wait

Next Actions:
• Follow-up meeting - ETA: 4th April 2026 (Friday)
• Begin model removal - ETA: 6th April 2026 (Monday, tentative)
```

## Special Handling

### Blockers
Automatically highlighted and formatted:
```
• Blocked: [concise description]
• Dependency: [team/system]
```

### Approvals
```
• Deployment approved - @Kannan (Slack)
• Budget approved (Finance)
```

### Prerequisites
```
• Prerequisite: SRE coordination required
• Test required: End-to-end validation
```

## Interactive Features

1. **Multiple Matches** - If searching finds multiple work items, I'll show you a list to choose from
2. **Status Confirmation** - I'll ask before changing status
3. **Missing ETAs** - If you mention action items without dates, I'll ask for ETAs
4. **Owner Assignment** - I'll ask who owns action items if not specified

## Input Formats Supported

```
W-12345678: Your update here
```

```
Update "search term" work item: Your update here
```

```
Add to the model deployment work item that testing is complete
```

## Authentication

Requires Salesforce CLI authentication to GUS:
```bash
sf org login web --instance-url https://gus.my.salesforce.com --alias gus
```

I'll guide you through authentication if needed.

## Best For

- Meeting notes documentation
- Progress updates
- Blocker reporting
- Action item tracking
- Resource sharing
- Timeline updates
- Status changes

## Benefits

✅ **Saves time** - No manual formatting
✅ **Consistency** - Same structure every time
✅ **Clarity** - Sharp, scannable bullets
✅ **Accountability** - Clear action items with ETAs and owners
✅ **Traceability** - Dated entries with absolute dates

---

**Ready to use!** Just tell me about any work item update and I'll handle the formatting, date conversion, action extraction, and GUS update automatically. 🚀
