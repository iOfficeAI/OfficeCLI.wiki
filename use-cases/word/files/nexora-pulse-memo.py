#!/usr/bin/env python3
"""Internal Memo: Nexora Pulse Launch — OfficeCLI use case script."""

import json
import subprocess
import tempfile
import os

FILE = "nexora-pulse-memo.docx"


def batch(commands):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(commands, f)
        f.flush()
        result = subprocess.run(
            ["officecli", "batch", FILE, "--input", f.name],
            capture_output=True, text=True
        )
        os.unlink(f.name)
        if result.returncode != 0:
            print(result.stderr or result.stdout)
            raise RuntimeError(f"Batch failed: {result.returncode}")
        print(result.stdout, end="")


# Turn 1: Create memo
subprocess.run(["officecli", "create", FILE], check=True)

batch([
    {"command": "set", "path": "/", "props": {"title": "Internal Memo – Nexora Pulse Launch", "author": "Sarah Chen"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "INTERNAL MEMO", "style": "Heading1", "align": "center"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "To: All Company Staff"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "From: Sarah Chen, Marketing Manager"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Date: April 5, 2026"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Re: Nexora Pulse Product Launch"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "We are excited to announce the upcoming launch of Nexora Pulse, our new customer analytics dashboard designed to provide real-time insights and help our teams make data-driven decisions faster than ever."}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Launch Date: Nexora Pulse will officially go live on April 22nd. Mark your calendars!"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Company-Wide Demo: Join us on April 18th at 2:00 PM for a live walkthrough of the platform. This is a great opportunity to see Nexora Pulse in action, ask questions, and get familiar with the features before launch. All staff are encouraged to attend."}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "We look forward to sharing this milestone with the entire team. Please reach out to the Marketing team if you have any questions in the meantime."}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Best regards,"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Sarah Chen"}},
    {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Marketing Manager"}},
])

# Turn 2: Change demo time from 2pm to 3pm
subprocess.run([
    "officecli", "set", FILE, "/",
    "--prop", "find=2:00 PM", "--prop", "replace=3:00 PM"
], check=True)

subprocess.run(["officecli", "validate", FILE], check=True)
print(f"\nDone: {FILE}")
