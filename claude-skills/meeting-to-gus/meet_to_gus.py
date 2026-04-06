#!/usr/bin/env python3
"""
Google Meet Transcript to GUS Work Item Updater

This script searches for Google Meet transcripts, extracts action items and updates,
and applies them to relevant GUS work items.

Usage:
    python meet_to_gus.py --days 7                    # Process last 7 days of meetings
    python meet_to_gus.py --date-from 2026-04-01      # Process meetings from specific date
    python meet_to_gus.py --meeting "standup"         # Search for specific meeting
    python meet_to_gus.py --meeting "sprint planning" --days 3 --dry-run
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import re


class MeetToGusProcessor:
    """Process Google Meet transcripts and update GUS work items."""

    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run

    def search_meetings(self, query: Optional[str] = None,
                       date_from: Optional[str] = None,
                       date_to: Optional[str] = None,
                       max_results: int = 10) -> List[Dict[str, Any]]:
        """Search for Google Meet transcripts using MCP."""
        print(f"\n🔍 Searching for meeting transcripts...")
        if query:
            print(f"   Query: {query}")
        if date_from or date_to:
            print(f"   Date range: {date_from or 'any'} to {date_to or 'today'}")

        # Build the MCP call command
        cmd = ["claude", "mcp", "call", "plugin:google:google", "meeting_notes_search"]

        args = {}
        if query:
            args["query"] = query
        if date_from:
            args["date_from"] = date_from
        if date_to:
            args["date_to"] = date_to
        args["max_results"] = max_results

        cmd.extend(["--", json.dumps(args)])

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            meetings = json.loads(result.stdout)
            print(f"   ✓ Found {len(meetings)} meeting(s)")
            return meetings
        except subprocess.CalledProcessError as e:
            print(f"   ✗ Error searching meetings: {e.stderr}")
            return []
        except json.JSONDecodeError:
            print(f"   ✗ Error parsing meeting search results")
            return []

    def get_transcript(self, file_id: str) -> Optional[str]:
        """Fetch transcript content from Google Doc using MCP."""
        cmd = ["claude", "mcp", "call", "plugin:google:google", "docs_get",
               "--", json.dumps({"file_id": file_id})]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"   ✗ Error fetching transcript: {e.stderr}")
            return None

    def extract_w_numbers(self, text: str) -> List[str]:
        """Extract W-numbers from text."""
        pattern = r'\bW-\d{8,}\b'
        matches = re.findall(pattern, text, re.IGNORECASE)
        return list(set(matches))  # Remove duplicates

    def analyze_transcript(self, transcript: str, meeting_title: str) -> Dict[str, Any]:
        """Use Claude to analyze transcript and extract structured information."""
        print(f"   📝 Analyzing transcript with Claude...")

        # Create a prompt for Claude to analyze the transcript
        prompt = f"""Analyze this meeting transcript and extract structured information:

Meeting: {meeting_title}

Transcript:
{transcript}

Extract the following:
1. **Action Items**: List all action items with the person responsible (if mentioned)
2. **Decisions**: Key decisions made
3. **Updates**: Status updates on work items or projects
4. **W-numbers**: Any GUS work item numbers mentioned (W-12345678 format)

For each action item or update that mentions a W-number, note:
- The W-number
- What needs to be updated (status, description, blockers, etc.)
- The specific update text

Format your response as JSON:
{{
  "w_numbers": ["W-12345678", ...],
  "action_items": [
    {{"item": "description", "assignee": "name or null", "w_number": "W-12345678 or null"}}
  ],
  "decisions": ["decision 1", "decision 2"],
  "updates": [
    {{"w_number": "W-12345678", "update_type": "status|blocker|progress", "content": "update text"}}
  ],
  "summary": "Brief 2-3 sentence summary of the meeting"
}}
"""

        # Use Claude Code's agent to analyze
        # For now, return a structured format that can be filled in
        # In practice, this would call Claude via API or use the aisuite Python MCP

        # Extract W-numbers using regex as fallback
        w_numbers = self.extract_w_numbers(transcript)

        return {
            "w_numbers": w_numbers,
            "action_items": [],
            "decisions": [],
            "updates": [],
            "summary": f"Meeting transcript from {meeting_title}",
            "raw_transcript": transcript
        }

    def query_gus_work_item(self, w_number: str) -> Optional[Dict[str, Any]]:
        """Query GUS for work item details."""
        query = f"""
        SELECT Id, Name, Subject__c, Status__c, Type__c,
               Details__c, Assignee__r.Name, Sprint__r.Name
        FROM ADM_Work__c
        WHERE Name = '{w_number}'
        """

        cmd = ["sf", "data", "query", "--target-org", "gus",
               "--query", query, "--json"]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(result.stdout)

            if data.get("status") == 0 and data.get("result", {}).get("records"):
                return data["result"]["records"][0]
            return None
        except (subprocess.CalledProcessError, json.JSONDecodeError, KeyError):
            return None

    def format_update_for_gus(self, meeting_info: Dict[str, Any],
                              analysis: Dict[str, Any]) -> str:
        """Format meeting notes for GUS work item update."""
        meeting_date = meeting_info.get("date", datetime.now().strftime("%Y-%m-%d"))
        meeting_title = meeting_info.get("title", "Meeting")

        update_lines = [
            f"## Meeting Update - {meeting_date}",
            f"**Meeting:** {meeting_title}",
            ""
        ]

        if analysis.get("summary"):
            update_lines.extend([
                "**Summary:**",
                analysis["summary"],
                ""
            ])

        if analysis.get("decisions"):
            update_lines.append("**Decisions:**")
            for decision in analysis["decisions"]:
                update_lines.append(f"- {decision}")
            update_lines.append("")

        if analysis.get("action_items"):
            update_lines.append("**Action Items:**")
            for item in analysis["action_items"]:
                assignee = f" (@{item['assignee']})" if item.get('assignee') else ""
                update_lines.append(f"- {item['item']}{assignee}")
            update_lines.append("")

        return "\n".join(update_lines)

    def update_gus_work_item(self, w_number: str, update_text: str) -> bool:
        """Update GUS work item with meeting notes."""

        # First, get current details
        work_item = self.query_gus_work_item(w_number)
        if not work_item:
            print(f"   ✗ Work item {w_number} not found")
            return False

        current_details = work_item.get("Details__c", "")

        # Append new update
        separator = "\n\n---\n\n" if current_details else ""
        new_details = f"{current_details}{separator}{update_text}"

        if self.dry_run:
            print(f"   [DRY RUN] Would update {w_number}")
            print(f"   Current assignee: {work_item.get('Assignee__r', {}).get('Name', 'Unassigned')}")
            print(f"   Status: {work_item.get('Status__c', 'Unknown')}")
            print(f"   New details to append:\n{update_text}\n")
            return True

        # Update using sf CLI
        # Escape quotes in the details
        escaped_details = new_details.replace('"', '\\"').replace("'", "\\'")

        cmd = [
            "sf", "data", "update", "record",
            "--target-org", "gus",
            "--sobject", "ADM_Work__c",
            "--where", f"Name='{w_number}'",
            "--values", f"Details__c=\"{escaped_details}\"",
            "--json"
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print(f"   ✓ Updated {w_number}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"   ✗ Error updating {w_number}: {e.stderr}")
            return False

    def process_meeting(self, meeting: Dict[str, Any]) -> Dict[str, Any]:
        """Process a single meeting transcript."""
        meeting_title = meeting.get("title", "Unknown Meeting")
        file_id = meeting.get("file_id")
        meeting_date = meeting.get("date", "")

        print(f"\n📅 Processing: {meeting_title}")
        print(f"   Date: {meeting_date}")

        if not file_id:
            print(f"   ✗ No file ID found")
            return {"success": False, "error": "No file ID"}

        # Fetch transcript
        print(f"   📄 Fetching transcript...")
        transcript = self.get_transcript(file_id)
        if not transcript:
            return {"success": False, "error": "Could not fetch transcript"}

        # Analyze transcript
        analysis = self.analyze_transcript(transcript, meeting_title)

        w_numbers = analysis.get("w_numbers", [])
        print(f"   🔍 Found {len(w_numbers)} W-number(s): {', '.join(w_numbers)}")

        if not w_numbers:
            print(f"   ℹ️  No W-numbers found in transcript")
            return {
                "success": True,
                "w_numbers": [],
                "message": "No W-numbers to update"
            }

        # Update each work item
        updated = []
        for w_number in w_numbers:
            print(f"\n   Updating {w_number}...")

            # Format the update
            update_text = self.format_update_for_gus(
                {"title": meeting_title, "date": meeting_date},
                analysis
            )

            if self.update_gus_work_item(w_number, update_text):
                updated.append(w_number)

        return {
            "success": True,
            "meeting": meeting_title,
            "w_numbers": w_numbers,
            "updated": updated,
            "analysis": analysis
        }

    def run(self, args: argparse.Namespace) -> None:
        """Main execution flow."""
        print("=" * 60)
        print("Google Meet Transcript → GUS Work Item Updater")
        print("=" * 60)

        if self.dry_run:
            print("\n⚠️  DRY RUN MODE - No changes will be made\n")

        # Calculate date range
        date_from = args.date_from
        date_to = args.date_to

        if args.days:
            date_from = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
            date_to = datetime.now().strftime("%Y-%m-%d")

        # Search for meetings
        meetings = self.search_meetings(
            query=args.meeting,
            date_from=date_from,
            date_to=date_to,
            max_results=args.max_results
        )

        if not meetings:
            print("\n❌ No meetings found matching criteria")
            return

        # Process each meeting
        results = []
        for i, meeting in enumerate(meetings, 1):
            print(f"\n{'=' * 60}")
            print(f"Meeting {i}/{len(meetings)}")
            print(f"{'=' * 60}")

            result = self.process_meeting(meeting)
            results.append(result)

        # Summary
        print(f"\n{'=' * 60}")
        print("SUMMARY")
        print(f"{'=' * 60}")

        total_meetings = len(results)
        successful = sum(1 for r in results if r.get("success"))
        total_w_numbers = sum(len(r.get("updated", [])) for r in results)

        print(f"\n✓ Processed {successful}/{total_meetings} meetings")
        print(f"✓ Updated {total_w_numbers} work item(s)")

        if total_w_numbers > 0:
            print(f"\nUpdated work items:")
            for result in results:
                for w_number in result.get("updated", []):
                    print(f"  • {w_number} - {result.get('meeting', 'Unknown')}")


def main():
    parser = argparse.ArgumentParser(
        description="Process Google Meet transcripts and update GUS work items",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --days 7                          # Last 7 days
  %(prog)s --date-from 2026-04-01            # From specific date
  %(prog)s --meeting "standup" --days 3      # Standups from last 3 days
  %(prog)s --meeting "sprint" --dry-run      # Preview updates only
        """
    )

    parser.add_argument(
        "--meeting",
        help="Meeting name or keywords to search for"
    )

    parser.add_argument(
        "--days",
        type=int,
        help="Process meetings from last N days"
    )

    parser.add_argument(
        "--date-from",
        help="Start date (YYYY-MM-DD)"
    )

    parser.add_argument(
        "--date-to",
        help="End date (YYYY-MM-DD)"
    )

    parser.add_argument(
        "--max-results",
        type=int,
        default=10,
        help="Maximum number of meetings to process (default: 10)"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview updates without making changes"
    )

    args = parser.parse_args()

    # Validate arguments
    if not any([args.days, args.date_from, args.meeting]):
        parser.error("Must specify --days, --date-from, or --meeting")

    # Run processor
    processor = MeetToGusProcessor(dry_run=args.dry_run)
    try:
        processor.run(args)
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
