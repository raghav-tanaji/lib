# ✅ MLM Meeting - GUS Work Items Created

**Source:** MLM daily sync - April 3, 2026  
**Meeting Notes:** [Gemini Doc](https://docs.google.com/document/d/1ctLPHJteOW6hPxL8-TWNqx1rGEeGt2VZOg62rGvRZzQ)  
**Cloned from:** W-21601063

---

## Successfully Created Work Items

All 4 work items have been created in GUS and are marked as **New** status.

| # | W-Number | Subject | Type | Priority |
|---|----------|---------|------|----------|
| 1 | **W-21898155** | [MLM Phase 2] ML Console UX & Performance Testing | User Story | P2 |
| 2 | **W-21898159** | [MLM Phase 2] Model Library - State Management & OpenSearch | Bug | P1 |
| 3 | **W-21898163** | [MLM Phase 2] Einstein base/v2 expired weights - 404 errors | Bug | P1 |
| 4 | **W-21898165** | [MLM Phase 2] End-to-End Flow Demo & Redeploy Flow | User Story | P2 |

---

## Details

### W-21898155: ML Console UX & Performance Testing

**Type:** User Story  
**Status:** New  
**Sprint:** 2026.04a-AIPlatformModelServing  
**GUS Link:** [View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XU2tFYAT/view)

**Context:**
- Utkarsh Arora working on ML Console UX
- Performance testing for MLC needed
- Awaiting Dan approval for task assignment and PR rights

**Action Items:**
- Consult with Dan on perf testing assignment
- Confirm PR rights requirements
- Define UX scope and perf testing framework

---

### W-21898159: Model Library State Management Issues

**Type:** Bug  
**Status:** New  
**Priority:** P1  
**Sprint:** 2026.04a-AIPlatformModelServing  
**GUS Link:** [View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XTlJkYAL/view)

**Problem:**
- Model library becoming too complex
- Heavy OpenSearch usage for state management
- Requests expiring, causing 4-day timeline extension

**Impact:**
- Blocking end-to-end flow completion
- Performance degradation

**Action Items:**
- Investigate OpenSearch usage patterns
- Consider alternative state management
- Optimize query performance

---

### W-21898163: Einstein base/v2 Expired Weights

**Type:** Bug  
**Status:** New  
**Priority:** P1  
**Sprint:** 2026.04a-AIPlatformModelServing  
**GUS Link:** [View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XToHPYA1/view)

**Problem:**
- Einstein base/v2 model weights expired
- 404 errors during redeploy flow testing
- Discovered by Gajendra Dagur and Srividya Tata

**Impact:**
- Blocking redeploy flow testing
- Cannot complete E2E demo

**Action Items:**
- Verify weight storage and expiration policies
- Restore/regenerate Einstein base/v2 weights
- Update weight management process
- Retest redeploy flow

---

### W-21898165: End-to-End Flow Demo Completion

**Type:** User Story  
**Status:** New  
**Sprint:** 2026.04a-AIPlatformModelServing  
**GUS Link:** [View](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XToHUYA1/view)

**Current Status:**
- Audit flow: NOT ready
- Redeploy flow: Working but needs error messaging
- Clean demo: Not possible yet

**Blockers:**
- Einstein base/v2 expired weights (W-21898163)
- Model library state issues (W-21898159)
- S3 validation in progress
- 4-day timeline extension

**Action Items:**
- Fix blocking issues
- Implement proper error messages for redeploy flow
- Complete audit flow development
- Schedule demo after blockers resolved

---

## Summary

✅ **4 work items created** from MLM daily sync meeting  
📅 **All assigned to sprint:** 2026.04a-AIPlatformModelServing  
🏷️ **All tagged:** AI Platform Model Serving  
🚦 **Status:** All marked as "New"  

### Priority Breakdown:
- **2 P1 bugs** (Model Library, Expired Weights)
- **2 P2 stories** (ML Console UX, E2E Demo)

### Dependencies:
- W-21898165 (E2E Demo) is blocked by W-21898159 and W-21898163
- All items relate to MLM Phase 2 completion

---

## Next Steps

1. **Assign work items** to appropriate team members:
   - W-21898155 → Utkarsh Arora (pending Dan approval)
   - W-21898159 → Leeladhar Giri
   - W-21898163 → Gajendra Dagur / Srividya Tata
   - W-21898165 → Srividya Tata / Raghav Tanaji

2. **Prioritize P1 bugs** (W-21898159, W-21898163) as they're blocking the demo

3. **Track in daily standup** - reference these W-numbers in future meetings

4. **Update as needed** - Meeting notes are already linked in each work item

---

## Quick Links

- [W-21898155 - ML Console UX](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XU2tFYAT/view)
- [W-21898159 - Model Library State](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XTlJkYAL/view)
- [W-21898163 - Expired Weights](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XToHPYA1/view)
- [W-21898165 - E2E Flow Demo](https://gus.lightning.force.com/lightning/r/ADM_Work__c/a07EE00002XToHUYA1/view)
- [Meeting Notes](https://docs.google.com/document/d/1ctLPHJteOW6hPxL8-TWNqx1rGEeGt2VZOg62rGvRZzQ)
