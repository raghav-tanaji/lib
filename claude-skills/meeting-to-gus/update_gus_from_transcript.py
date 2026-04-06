#!/usr/bin/env python3
"""
GUS Work Item Updater - Helper script for updating GUS with meeting notes.

This script handles the GUS update part. For fetching Google Meet transcripts,
use Claude Code directly (see WORKFLOW.md).

Usage:
    python update_gus_from_transcript.py W-12345678 "Meeting notes here..."
    python update_gus_from_transcript.py --file updates.json
"""

import argparse
import json
import subprocess
import sys
from typing import Optional, Dict, Any


def query_gus_work_item(w_number: str) -> Optional[Dict[str, Any]]:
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


def update_gus_work_item(w_number: str, update_text: str, append: bool = True) -> bool:
    """Update GUS work item Details field."""

    print(f"\n📝 Updating {w_number}...")

    # Get current details
    work_item = query_gus_work_item(w_number)
    if not work_item:
        print(f"   ✗ Work item {w_number} not found")
        return False

    print(f"   Current status: {work_item.get('Status__c', 'Unknown')}")
    print(f"   Assignee: {work_item.get('Assignee__r', {}).get('Name', 'Unassigned')}")

    if append:
        current_details = work_item.get("Details__c", "")
        separator = "\n\n---\n\n" if current_details else ""
        new_details = f"{current_details}{separator}{update_text}"
    else:
        new_details = update_text

    # Escape for shell
    escaped_details = new_details.replace("\\", "\\\\").replace('"', '\\"')

    cmd = [
        "sf", "data", "update", "record",
        "--target-org", "gus",
        "--sobject", "ADM_Work__c",
        "--where", f"Name='{w_number}'",
        "--values", f'Details__c="{escaped_details}"',
        "--json"
    ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"   ✓ Successfully updated {w_number}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"   ✗ Error updating {w_number}")
        print(f"   {e.stderr}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Update GUS work items with meeting notes",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Update single work item
  %(prog)s W-12345678 "Meeting update: discussed implementation"

  # Update from JSON file
  %(prog)s --file updates.json

  # JSON format:
  {
    "W-12345678": "Update text here",
    "W-87654321": "Another update"
  }
        """
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("w_number", nargs='?', help="Work item number (W-12345678)")
    group.add_argument("--file", help="JSON file with multiple updates")

    parser.add_argument("update_text", nargs='?', help="Update text to add")
    parser.add_argument("--replace", action="store_true",
                       help="Replace Details instead of appending")
    parser.add_argument("--dry-run", action="store_true",
                       help="Show what would be updated without making changes")

    args = parser.parse_args()

    if args.file:
        # Batch update from file
        try:
            with open(args.file, 'r') as f:
                updates = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"❌ Error reading file: {e}")
            sys.exit(1)

        print(f"📋 Processing {len(updates)} work item(s) from {args.file}")

        if args.dry_run:
            print("\n⚠️  DRY RUN MODE - No changes will be made\n")
            for w_number, text in updates.items():
                print(f"\n{w_number}:")
                print(f"  {text[:100]}..." if len(text) > 100 else f"  {text}")
            return

        success = 0
        for w_number, update_text in updates.items():
            if update_gus_work_item(w_number, update_text, append=not args.replace):
                success += 1

        print(f"\n✓ Successfully updated {success}/{len(updates)} work items")

    else:
        # Single update
        if not args.update_text:
            parser.error("update_text is required when not using --file")

        if args.dry_run:
            print("\n⚠️  DRY RUN MODE - No changes will be made\n")
            print(f"Would update {args.w_number}:")
            print(f"  {args.update_text}")
            return

        success = update_gus_work_item(
            args.w_number,
            args.update_text,
            append=not args.replace
        )

        sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
