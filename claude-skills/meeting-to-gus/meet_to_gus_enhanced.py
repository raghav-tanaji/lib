#!/usr/bin/env python3
"""
Enhanced version with Claude API integration for intelligent transcript analysis.

To use this version:
1. Install: pip install anthropic
2. Set environment variable: export ANTHROPIC_API_KEY=your-key
3. Run normally: python meet_to_gus_enhanced.py --days 7
"""

import os
from meet_to_gus import MeetToGusProcessor
from typing import Dict, Any
import json


class EnhancedMeetToGusProcessor(MeetToGusProcessor):
    """Enhanced processor with Claude API for intelligent transcript analysis."""

    def __init__(self, dry_run: bool = False):
        super().__init__(dry_run)
        self.use_claude = True

        # Check if Claude API is available
        try:
            import anthropic
            api_key = os.environ.get("ANTHROPIC_API_KEY")
            if not api_key:
                print("⚠️  ANTHROPIC_API_KEY not set, falling back to regex-only extraction")
                self.use_claude = False
            else:
                self.client = anthropic.Anthropic(api_key=api_key)
        except ImportError:
            print("⚠️  anthropic package not installed, falling back to regex-only extraction")
            print("   Install with: pip install anthropic")
            self.use_claude = False

    def analyze_transcript(self, transcript: str, meeting_title: str) -> Dict[str, Any]:
        """Use Claude API to intelligently analyze transcript."""

        if not self.use_claude:
            # Fall back to parent's regex-based extraction
            return super().analyze_transcript(transcript, meeting_title)

        print(f"   🤖 Analyzing with Claude API...")

        prompt = f"""Analyze this meeting transcript and extract structured information.

Meeting Title: {meeting_title}

Transcript:
{transcript}

Extract and return JSON with:
1. **w_numbers**: Array of all GUS work item numbers mentioned (format: W-12345678)
2. **action_items**: Array of objects with:
   - item: Description of action item
   - assignee: Person responsible (or null if not mentioned)
   - w_number: Related W-number (or null if not mentioned)
   - priority: "high", "medium", "low", or null
3. **decisions**: Array of key decisions made in the meeting
4. **updates**: Array of status updates with:
   - w_number: The work item number (or null if general update)
   - update_type: "status" | "blocker" | "progress" | "completion"
   - content: The update text
5. **blockers**: Array of blockers mentioned with:
   - description: The blocker
   - w_number: Related W-number (or null)
   - owner: Who is blocked (or null)
6. **summary**: 2-3 sentence summary of the meeting

Be thorough in extracting W-numbers - look for patterns like:
- "W-12345678"
- "working on W 12345678"
- "bug W-12345678"
- References in URLs or tickets

Return ONLY valid JSON, no other text.
"""

        try:
            message = self.client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=4000,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # Extract JSON from response
            response_text = message.content[0].text

            # Try to find JSON in the response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1

            if json_start != -1 and json_end > json_start:
                json_text = response_text[json_start:json_end]
                analysis = json.loads(json_text)

                print(f"   ✓ Extracted {len(analysis.get('w_numbers', []))} W-numbers")
                print(f"   ✓ Found {len(analysis.get('action_items', []))} action items")
                print(f"   ✓ Found {len(analysis.get('decisions', []))} decisions")

                return analysis
            else:
                raise ValueError("No JSON found in response")

        except Exception as e:
            print(f"   ⚠️  Claude API error: {e}")
            print(f"   Falling back to regex extraction...")
            return super().analyze_transcript(transcript, meeting_title)

    def format_update_for_gus(self, meeting_info: Dict[str, Any],
                              analysis: Dict[str, Any]) -> str:
        """Enhanced formatting with more detailed sections."""
        meeting_date = meeting_info.get("date", "")
        meeting_title = meeting_info.get("title", "Meeting")

        sections = [
            f"## 📅 Meeting Update - {meeting_date}",
            f"**Meeting:** {meeting_title}",
            ""
        ]

        # Summary
        if analysis.get("summary"):
            sections.extend([
                "### Summary",
                analysis["summary"],
                ""
            ])

        # Decisions
        if analysis.get("decisions"):
            sections.append("### ✅ Decisions")
            for decision in analysis["decisions"]:
                sections.append(f"- {decision}")
            sections.append("")

        # Action Items
        if analysis.get("action_items"):
            sections.append("### 📋 Action Items")
            for item in analysis["action_items"]:
                assignee = f" **@{item['assignee']}**" if item.get('assignee') else ""
                priority = f" `[{item['priority'].upper()}]`" if item.get('priority') else ""
                w_ref = f" ({item['w_number']})" if item.get('w_number') else ""
                sections.append(f"- {item['item']}{assignee}{priority}{w_ref}")
            sections.append("")

        # Status Updates
        if analysis.get("updates"):
            sections.append("### 🔄 Status Updates")
            for update in analysis["updates"]:
                update_type = update.get('update_type', 'update').upper()
                w_ref = f" ({update['w_number']})" if update.get('w_number') else ""
                sections.append(f"- **[{update_type}]**{w_ref} {update['content']}")
            sections.append("")

        # Blockers
        if analysis.get("blockers"):
            sections.append("### 🚧 Blockers")
            for blocker in analysis["blockers"]:
                owner = f" - **{blocker['owner']}**" if blocker.get('owner') else ""
                w_ref = f" ({blocker['w_number']})" if blocker.get('w_number') else ""
                sections.append(f"- {blocker['description']}{owner}{w_ref}")
            sections.append("")

        sections.append("---")
        sections.append(f"*Auto-generated from meeting transcript*")

        return "\n".join(sections)


# Override the main execution to use enhanced processor
if __name__ == "__main__":
    import sys
    from meet_to_gus import main as original_main, argparse

    # Parse args
    parser = argparse.ArgumentParser(
        description="Enhanced Google Meet to GUS updater with Claude API"
    )
    parser.add_argument("--meeting", help="Meeting keywords")
    parser.add_argument("--days", type=int, help="Last N days")
    parser.add_argument("--date-from", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--date-to", help="End date (YYYY-MM-DD)")
    parser.add_argument("--max-results", type=int, default=10)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()

    if not any([args.days, args.date_from, args.meeting]):
        parser.error("Must specify --days, --date-from, or --meeting")

    # Use enhanced processor
    processor = EnhancedMeetToGusProcessor(dry_run=args.dry_run)

    try:
        processor.run(args)
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
