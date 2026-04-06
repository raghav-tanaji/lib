# GUS Work Item Update - Examples (Updated with Sharp Bullets & ETAs)

## Example 1: Meeting Notes with Action Items & ETAs

**User Input:**
```
W-21849566: Had checkpoint meeting with Stefan and Amit today. The deletion is currently blocked because of an ongoing fit test failure that's preventing successful removal from the model store. We agreed that the primary condition for proceeding is getting the Model Store fix resolved first. The full removal will only start after we can successfully remove a model from both SageMaker and the model store as a test. The team agreed to mark removal steps as complete or not applicable and allow the Model Serving Team to clean out non-Model Store artifacts while we wait. We'll start removing models after a follow-up meeting on Friday, tentatively planning for Monday.
```

**What Claude Does:**
1. Fetches W-21849566
2. Analyzes verbose input and extracts key points
3. Creates sharp, concise bullet points
4. Identifies action items with ETAs
5. Converts "today" → "2nd April 2026"
6. Converts "Friday" → "4th April 2026"
7. Converts "Monday" → "6th April 2026"

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Checkpoint Meeting with @Stefan Eberl / @Amit Gupta</strong></p>
<ul>
  <li>Blocked: Fit test failure preventing model store removal</li>
  <li>Prerequisite: Model Store fix deployment required</li>
  <li>Test required: Successful removal from SageMaker + model store</li>
  <li>Approved: Model Serving Team to clean non-Model Store artifacts</li>
  <li>Removal steps marked complete/not applicable during wait</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Follow-up meeting - ETA: 4th April 2026 (Friday)</li>
  <li>Begin model removal - ETA: 6th April 2026 (Monday, tentative)</li>
</ul>
```

---

## Example 2: Budget Approval with Status Change

**User Input:**
```
W-21778296: Budget approved for stage deployment. Good to proceed. Kannan gave go-ahead in Slack thread. Status: In Progress
```

**What Claude Does:**
1. Fetches W-21778296
2. Asks to confirm status change to "In Progress"
3. Creates concise bullets
4. Identifies implicit action item (proceed with deployment)
5. Asks user for deployment ETA if not provided

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Deployment Approval</strong></p>
<ul>
  <li>Stage deployment budget approved</li>
  <li>Go-ahead received - @Kannan Somangili (Slack)</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Proceed with stage deployment - ETA: 5th April 2026</li>
</ul>
```

*Note: If user doesn't provide ETA, Claude asks: "What's the ETA for stage deployment?"*

---

## Example 3: Blocker Identification

**User Input:**
```
Update chinese model item: Can't proceed until model store fix is deployed. Waiting on platform team. Should be ready by end of week.
```

**What Claude Does:**
1. Searches for "chinese model" work items
2. Identifies blocker
3. Converts "end of week" → "6th April 2026"
4. Creates action items

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Blocker Identified</strong></p>
<ul>
  <li>Blocked: Awaiting model store fix deployment</li>
  <li>Dependency: Platform team</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Monitor platform team progress - ETA: Ongoing</li>
  <li>Resume work post-fix - ETA: 6th April 2026 (week end)</li>
</ul>
```

---

## Example 4: Adding Resources with Next Steps

**User Input:**
```
Add to W-21849566:
Gemini meeting notes: https://docs.google.com/document/d/ABC123
Model spreadsheet: https://docs.google.com/spreadsheets/d/XYZ789
Need to review these docs and align with Srikanta by tomorrow.
```

**What Claude Does:**
1. Fetches work item
2. Formats resources section
3. Extracts action item with owner and ETA
4. Converts "tomorrow" → "3rd April 2026"

**Result:**
```html
<p><strong>Resources:</strong></p>
<ul>
  <li>Gemini meeting notes: <a href="https://docs.google.com/document/d/ABC123" target="_blank">https://docs.google.com/document/d/ABC123</a></li>
  <li>Model spreadsheet: <a href="https://docs.google.com/spreadsheets/d/XYZ789" target="_blank">https://docs.google.com/spreadsheets/d/XYZ789</a></li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Review documentation - ETA: 3rd April 2026</li>
  <li>Align with @Srikanta Prasad - ETA: 3rd April 2026</li>
</ul>
```

---

## Example 5: Complex Update with Multiple Sections

**User Input:**
```
W-12345678: Team sync today. Key points discussed:
1. Stage deployment budget was approved by finance
2. Kannan gave approval via Slack for us to proceed
3. We need to coordinate with the SRE team before going ahead
4. The deployment is scheduled for this Friday
5. There's a PR for LLMG changes that only deprecates models, doesn't remove them yet
6. We should align with Srikanta to ensure all traces are removed

Status: Ready for Review
```

**What Claude Does:**
1. Fetches W-12345678
2. Asks to confirm status change
3. Converts numbered list to sharp bullets
4. Identifies multiple action items
5. Converts "today" → "2nd April 2026"
6. Converts "this Friday" → "4th April 2026"
7. Extracts PR link context

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Team Sync - Key Decisions</strong></p>
<ul>
  <li>Stage deployment budget approved (Finance)</li>
  <li>Deployment approved - @Kannan (Slack)</li>
  <li>Prerequisite: SRE team coordination required</li>
  <li>LLMG PR: Deprecation only (no removal)</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Coordinate with SRE team - ETA: Before 4th April 2026</li>
  <li>Deploy to stage - ETA: 4th April 2026 (Friday)</li>
  <li>Align with @Srikanta Prasad on complete removal - ETA: TBD</li>
</ul>
```

---

## Example 6: Progress Update with Completion

**User Input:**
```
W-11111111: Testing completed yesterday. Found 2 minor issues but they're not blockers. Documented in the test report. Ready for production rollout tomorrow morning.
```

**What Claude Does:**
1. Converts "yesterday" → "1st April 2026"
2. Converts "tomorrow morning" → "3rd April 2026"
3. Summarizes findings concisely
4. Creates action item with specific ETA

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Testing Complete</strong></p>
<ul>
  <li>Testing completed: 1st April 2026</li>
  <li>2 minor issues identified (non-blocking)</li>
  <li>Documented in test report</li>
  <li>Ready for production</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Production rollout - ETA: 3rd April 2026 (morning)</li>
</ul>
```

---

## Example 7: Recurring Task Setup

**User Input:**
```
Update model deployment work: Need to set up weekly check-ins with the team starting next Monday. Also need to prepare Q2 roadmap by end of month.
```

**What Claude Does:**
1. Searches for "model deployment" work items
2. Converts "next Monday" → "6th April 2026"
3. Converts "end of month" → "30th April 2026"
4. Identifies recurring and one-time actions

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Planning Updates</strong></p>
<ul>
  <li>Weekly team check-ins scheduled</li>
  <li>Q2 roadmap preparation initiated</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Weekly team check-in - ETA: Starting 6th April 2026 (recurring)</li>
  <li>Complete Q2 roadmap - ETA: 30th April 2026</li>
</ul>
```

---

## Example 8: No Explicit Actions (Claude Infers)

**User Input:**
```
W-22222222: Discussed architecture changes with @John. Current approach won't scale. Need to rethink the data model.
```

**What Claude Does:**
1. Recognizes implicit action items
2. Creates action items even though not explicitly stated
3. Asks for ETA if not provided

**Result:**
```html
<p><br></p>
<p><strong>2nd April 2026: Architecture Review with @John</strong></p>
<ul>
  <li>Scalability issue identified with current approach</li>
  <li>Data model redesign required</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Rethink data model design - Owner: TBD, ETA: TBD</li>
  <li>Review proposed changes with @John - ETA: TBD</li>
</ul>
```

*Claude asks: "What's the ETA for the data model redesign? Who will own this?"*

---

## Comparison: Verbose vs. Sharp

### Before (Verbose):
```
We had a productive discussion with the team about the deployment strategy
and everyone agreed that we should move forward with the phased approach
that was proposed last week. There were some concerns raised about the
timeline but after reviewing the resource allocation we felt confident
that we can meet the deadline if we start next Monday.
```

### After (Sharp):
```html
<ul>
  <li>Deployment strategy: Phased approach approved (team consensus)</li>
  <li>Timeline concerns addressed via resource review</li>
  <li>Deadline: Achievable with current resources</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Begin phased deployment - ETA: 6th April 2026 (Monday)</li>
</ul>
```

---

## Template Patterns

### Meeting Notes Template
```
W-XXXXXXXX: [Meeting type] with @Person1 / @Person2
[Verbose meeting notes provided by user]

→ Transforms to:
• Decision 1
• Blocker identified: [description]
• Approval received: [description]

Next Actions:
• Action 1 - Owner: @Person, ETA: [Date]
• Action 2 - ETA: [Date]
```

### Status Update Template
```
W-XXXXXXXX: [Verbose status description]

→ Transforms to:
• Progress made: [concise]
• Current state: [concise]
• Blockers: [if any]

Next Actions:
• Next step - ETA: [Date]
```

### Resource Addition Template
```
W-XXXXXXXX: [Links and context]

→ Transforms to:
Resources:
• [Name]: [URL]

Next Actions:
• Review [resource] - ETA: [Date]
```
