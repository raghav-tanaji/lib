---
name: gus-update-workitem
description: Transform verbose GUS updates into sharp, actionable bullet points with automatic action items, ETAs, and date conversion. Use when updating GUS work item descriptions or status.
---

# GUS Work Item Update Skill

This skill helps update GUS work items with status changes and description updates, ensuring proper date formatting, sharp bullet points, action items, and ETA tracking.

## When to Use This Skill

Use this skill when the user wants to:
- Update a work item description with new information
- Change the status of a work item
- Add dated notes or updates to a work item
- Track progress with action items and ETAs
- Document meeting outcomes and next steps

## Input Format

The user can provide input in any of these formats:

### Format 1: Work Item Number + Update
```
W-12345678: Meeting with @Person about X. Status: In Progress
```

### Format 2: Search Term + Update
```
Update "model deployment" work item: Budget approved. Ready to proceed.
```

### Format 3: Direct Update Request
```
Update W-12345678 description with: Checkpoint meeting notes...
```

### Format 4: Natural Language
```
Add to the chinese model work item that we had a meeting today and decided to proceed on Monday
```

## Processing Steps

### Step 1: Find the Work Item

1. If a W-number is provided, fetch it directly:
   ```bash
   sf data query --target-org gus --query "SELECT Id, Name, Subject__c, Status__c, Details__c FROM ADM_Work__c WHERE Name = 'W-XXXXXXXX'" --json
   ```

2. If a search term is provided, search by Subject:
   ```bash
   sf data query --target-org gus --query "SELECT Id, Name, Subject__c, Status__c, Details__c FROM ADM_Work__c WHERE Assignee__r.Email = 'USER_EMAIL' AND Subject__c LIKE '%search_term%' AND Status__c NOT IN ('Closed','Fixed') ORDER BY LastModifiedDate DESC LIMIT 5" --json
   ```

3. If multiple matches found:
   - Display the list to the user with: W-number, Subject, Status
   - Ask the user to select which one to update
   - Use AskUserQuestion tool for selection

### Step 2: Update Status (Optional)

1. Display current status
2. Ask if status should be changed using AskUserQuestion with these options:
   - Keep current status (default)
   - New
   - In Progress
   - Ready for Review
   - Waiting
   - Triaged
   - Fixed
   - QA In Progress
   - Closed

3. If user selects a new status, update using REST API

### Step 3: Analyze and Summarize User Input

**CRITICAL: Process user input to create sharp, crisp bullet points**

1. **Extract key information:**
   - Meeting decisions/outcomes
   - Blockers or issues
   - Progress updates
   - Resources or links
   - Dates and timelines

2. **Identify action items:**
   - What needs to be done next
   - Who is responsible (if mentioned)
   - When it should be completed (ETA)

3. **Convert verbose descriptions to concise bullets:**
   - Remove filler words ("we discussed", "it was decided", etc.)
   - Focus on outcomes and actions
   - Use active voice
   - Keep each bullet to one clear point
   - Maximum 10-15 words per bullet

4. **Extract or infer ETAs:**
   - Look for date references ("Monday", "tomorrow", "next week", "end of Q2")
   - Convert to absolute dates
   - If no ETA mentioned but action item exists, ask user for ETA

**Examples of sharp bullet points:**

❌ **Verbose:**
"We had a discussion with the team and it was decided that we need to wait for the model store fix to be deployed before we can proceed with the deletion"

✅ **Sharp:**
"Blocked: Awaiting model store fix deployment"

❌ **Verbose:**
"Kannan Somangili has reviewed the request and provided approval for us to move forward with the stage deployment"

✅ **Sharp:**
"Stage deployment approved by @Kannan Somangili"

### Step 4: Format the Description Update

**CRITICAL: Always convert relative dates to absolute dates:**

- "today" → Actual date (e.g., "2nd April 2026")
- "tomorrow" → Next day's date
- "Monday", "Friday", etc. → Actual date for that day of the week
- "yesterday" → Previous day's date
- "next week" → Specific date range
- "end of month" → Last day of current month
- Keep absolute dates as-is (e.g., "6th April 2026")

**Standard Update Structure:**

```html
<p><br></p>
<p><strong>[DATE]: [CONCISE TITLE]</strong></p>
<ul>
  <li>Sharp bullet point 1</li>
  <li>Sharp bullet point 2</li>
  <li>Sharp bullet point 3</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Action item 1 - ETA: [Date]</li>
  <li>Action item 2 - Owner: @Person, ETA: [Date]</li>
  <li>Action item 3 - ETA: [Date]</li>
</ul>
```

**For meeting notes:**
```html
<p><br></p>
<p><strong>[DATE]: [Meeting Type] with @Person1 / @Person2</strong></p>
<ul>
  <li>Decision/outcome 1</li>
  <li>Blocker identified: [description]</li>
  <li>Agreement: [description]</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Action 1 - Owner: @Person, ETA: [Date]</li>
  <li>Action 2 - ETA: [Date]</li>
</ul>
```

**For status updates:**
```html
<p><br></p>
<p><strong>[DATE]: Status Update</strong></p>
<ul>
  <li>Current state summary</li>
  <li>Progress made</li>
  <li>Issues/blockers if any</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Next step - ETA: [Date]</li>
</ul>
```

**For blockers:**
```html
<p><br></p>
<p><strong>[DATE]: Blocker Identified</strong></p>
<ul>
  <li>Blocker: [concise description]</li>
  <li>Impact: [what's blocked]</li>
  <li>Resolution required: [what's needed]</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Unblock action - Owner: @Person, ETA: [Date]</li>
</ul>
```

**For resources/links:**
```html
<p><strong>Resources:</strong></p>
<ul>
  <li>[Brief description]: <a href="[URL]" target="_blank">[URL]</a></li>
</ul>
```

### Step 5: Handle ETAs

**ETA Format Rules:**

1. **Specific dates:**
   - Use: "ETA: 6th April 2026"
   - Not: "ETA: next Monday"

2. **Date ranges:**
   - Use: "ETA: 6th-10th April 2026"
   - Not: "ETA: next week"

3. **Uncertain/TBD:**
   - Use: "ETA: TBD (pending X)"
   - Use: "ETA: After model store fix"

4. **Recurring/ongoing:**
   - Use: "ETA: Weekly starting 7th April 2026"
   - Use: "ETA: Ongoing"

5. **If no ETA mentioned but action item exists:**
   - Ask user: "What's the ETA for [action item]?"
   - If user says "not sure", use "ETA: TBD"

### Step 6: Update the Work Item

1. Read the current description from the work item
2. Process user input into sharp bullets and action items
3. Format with proper structure and ETAs
4. Create a JSON file with the updated description:
   ```json
   {
     "Details__c": "[FULL_HTML_CONTENT]"
   }
   ```

5. Update using REST API:
   ```bash
   curl -X PATCH "https://gus.my.salesforce.com/services/data/v66.0/sobjects/ADM_Work__c/[RECORD_ID]" \
     -H "Authorization: Bearer [ACCESS_TOKEN]" \
     -H "Content-Type: application/json" \
     -d @/tmp/gus_update_[RANDOM].json
   ```

6. Verify the update by querying the work item again

### Step 7: Verification and Confirmation

1. **Query the work item again** to verify the update was successful
2. **Extract the newly added section** from the description (strip HTML tags for readability)
3. **Parse and format** the added content to show users what was documented

Display to the user in this format:

```
✅ Work item W-XXXXXXXX updated successfully!

📋 [Subject]
Status: [Old Status] → [New Status] (if changed)

📝 Added to Description:

[DATE]: [Title]
• Bullet point 1
• Bullet point 2
• Bullet point 3

Next Actions:
• Action 1 - ETA: [Date]
• Action 2 - ETA: [Date]

🔗 View in GUS: https://gus.lightning.force.com/lightning/r/ADM_Work__c/[RECORD_ID]/view
```

**IMPORTANT: Always show the actual content that was added** so the user can immediately see what was documented without opening GUS.

**Formatting guidelines for display:**
- Strip HTML tags (`<p>`, `<strong>`, `<ul>`, `<li>`, `<br>`) for clean text output
- Convert `<strong>` tags to **bold** in markdown
- Convert `<ul>/<li>` to bullet points (•)
- Preserve line breaks for readability
- Keep links formatted as `[text](url)` if present

## Writing Sharp Bullet Points - Guidelines

### DO:
✅ Start with action verbs or outcome statements
✅ Be specific and concrete
✅ Focus on what, who, when
✅ Use consistent tense (past for completed, present/future for ongoing)
✅ Include relevant context (names, dates, systems)
✅ Keep under 15 words when possible

### DON'T:
❌ Use filler words ("we", "it was", "there is")
❌ Write full sentences with subjects and predicates
❌ Include unnecessary details
❌ Be vague ("discussed various options")
❌ Mix multiple ideas in one bullet

### Examples:

| Verbose | Sharp |
|---------|-------|
| "We discussed with Stefan and Amit and they mentioned that the fit test is failing" | "Fit test failure reported by @Stefan/@Amit" |
| "Kannan has given approval for us to go ahead with the deployment" | "Deployment approved - @Kannan" |
| "The team agreed to wait until Friday before starting the removal process" | "Removal start date: 4th April 2026 (Friday)" |
| "There is a PR that needs to be reviewed for the metadata changes" | "PR pending review: metadata changes" |
| "We need to coordinate with the SRE team before proceeding" | "Prerequisite: SRE coordination required" |

## Date Formatting Rules

**IMPORTANT:** The user's input may contain relative date references. Always convert these to absolute dates before updating:

| User Input | Current Date | Formatted Output |
|------------|--------------|------------------|
| "today" | 2026-04-02 | "2nd April 2026" |
| "tomorrow" | 2026-04-02 | "3rd April 2026" |
| "Monday" | 2026-04-02 (Wed) | "6th April 2026" (next Monday) |
| "yesterday" | 2026-04-02 | "1st April 2026" |
| "next week" | 2026-04-02 | "7th-11th April 2026" |
| "end of month" | 2026-04-02 | "30th April 2026" |
| "Q2" | Any | "June 2026" or "Q2 2026" |

**Date format examples:**
- 1st, 2nd, 3rd, 4th... 21st, 22nd, 23rd, 24th, 31st
- Always include month name and year
- Format: "[Day][Ordinal] [Month] [Year]"

## Authentication

If GUS authentication fails:
1. Check if authenticated with: `sf org display --target-org gus --json`
2. If not authenticated, run: `sf org login web --instance-url https://gus.my.salesforce.com --alias gus`
3. Get access token: `sf org display --target-org gus --json | jq -r '.result.accessToken'`

## Examples

### Example 1: Meeting with Action Items

**User input:**
```
W-21849566: Had checkpoint meeting with Stefan and Amit today. The deletion is currently blocked because of an ongoing fit test failure that's preventing successful removal from the model store. We agreed that the primary condition for proceeding is getting the Model Store fix resolved first. The full removal will only start after we can successfully remove a model from both SageMaker and the model store as a test. The team agreed to mark removal steps as complete or not applicable and allow the Model Serving Team to clean out non-Model Store artifacts while we wait. We'll start removing models after a follow-up meeting on Friday, tentatively planning for Monday.
```

**Formatted output:**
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

### Example 2: Quick Status Update

**User input:**
```
W-21778296: Budget approved for stage deployment. Good to proceed. Kannan gave go-ahead in Slack thread.
```

**Formatted output:**
```html
<p><br></p>
<p><strong>2nd April 2026: Deployment Approval</strong></p>
<ul>
  <li>Stage deployment budget approved</li>
  <li>Go-ahead received - @Kannan Somangili (Slack)</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Proceed with stage deployment - ETA: TBD</li>
</ul>
```

*(If no ETA provided, ask user: "What's the ETA for stage deployment?")*

### Example 3: Blocker Identified

**User input:**
```
Update chinese model item: Can't proceed until model store fix is deployed. Waiting on platform team.
```

**Formatted output:**
```html
<p><br></p>
<p><strong>2nd April 2026: Blocker Identified</strong></p>
<ul>
  <li>Blocked: Awaiting model store fix deployment</li>
  <li>Dependency: Platform team</li>
</ul>
<p><strong>Next Actions:</strong></p>
<ul>
  <li>Monitor platform team fix - ETA: TBD</li>
  <li>Resume work post-deployment - ETA: After fix</li>
</ul>
```

## Error Handling

1. **Work item not found:**
   - Inform user
   - Suggest checking the W-number or search term
   - Offer to search their assigned work items

2. **Multiple matches:**
   - Display all matches with W-number, Subject, Status
   - Ask user to select the correct one

3. **Authentication failure:**
   - Guide user to authenticate: `sf org login web --instance-url https://gus.my.salesforce.com --alias gus`
   - Retry after authentication

4. **Update failure:**
   - Display error message
   - Suggest checking permissions or trying again

5. **Missing ETA for action item:**
   - Ask user for ETA
   - If unknown, use "ETA: TBD" with reason if provided

## Best Practices

1. **Always preserve existing content:** Append new content, never replace
2. **Be ruthlessly concise:** Every word must add value
3. **Extract action items:** Even if not explicitly stated, identify what needs to happen next
4. **Always include ETAs:** Ask if not provided
5. **Use consistent formatting:** Follow the HTML structure precisely
6. **Convert all dates:** No relative dates in the final output
7. **Highlight blockers:** Make them immediately visible
8. **Identify owners:** Tag people with @ when mentioned
9. **Clean up temp files:** Always remove temporary JSON files after use
10. **Verify updates:** Confirm content was added correctly

## Quick Reference Commands

```bash
# Get current user email
sf org display --target-org gus --json | jq -r '.result.username' | sed 's/@.*/@salesforce.com/'

# Search work items
sf data query --target-org gus --query "SELECT Id, Name, Subject__c, Status__c FROM ADM_Work__c WHERE Subject__c LIKE '%keyword%' LIMIT 5" --json

# Get access token
sf org display --target-org gus --json | jq -r '.result.accessToken'

# Update via REST API
curl -X PATCH "https://gus.my.salesforce.com/services/data/v66.0/sobjects/ADM_Work__c/RECORD_ID" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d @file.json
```
