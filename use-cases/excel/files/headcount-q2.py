#!/usr/bin/env python3
"""Q2 Headcount Tracking Sheet — OfficeCLI use case script."""

import json
import subprocess
import tempfile
import os

FILE = "headcount-q2.xlsx"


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


subprocess.run(["officecli", "create", FILE], check=True)

# Turn 1: Create headers, data rows, totals, formatting
H = {"bold": "true", "fill": "4472C4", "font.color": "FFFFFF", "halign": "center", "border.all": "thin"}
T = {"bold": "true", "fill": "D9E1F2", "border.all": "thin"}
B = {"border.all": "thin"}

batch([
    {"command": "set", "path": "/Sheet1/A1", "props": {"value": "Department", **H}},
    {"command": "set", "path": "/Sheet1/B1", "props": {"value": "Current Headcount", **H}},
    {"command": "set", "path": "/Sheet1/C1", "props": {"value": "Open Roles", **H}},
    {"command": "set", "path": "/Sheet1/D1", "props": {"value": "Monthly Salary Budget", **H}},
    {"command": "set", "path": "/Sheet1/A2", "props": {"value": "Engineering", **B}},
    {"command": "set", "path": "/Sheet1/B2", "props": {"value": "52", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/C2", "props": {"value": "6", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/D2", "props": {"value": "487000", "type": "number", "numFmt": "$#,##0", **B}},
    {"command": "set", "path": "/Sheet1/A3", "props": {"value": "Sales", **B}},
    {"command": "set", "path": "/Sheet1/B3", "props": {"value": "31", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/C3", "props": {"value": "4", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/D3", "props": {"value": "298000", "type": "number", "numFmt": "$#,##0", **B}},
    {"command": "set", "path": "/Sheet1/A4", "props": {"value": "Marketing", **B}},
    {"command": "set", "path": "/Sheet1/B4", "props": {"value": "18", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/C4", "props": {"value": "2", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/D4", "props": {"value": "164000", "type": "number", "numFmt": "$#,##0", **B}},
    {"command": "set", "path": "/Sheet1/A5", "props": {"value": "Operations", **B}},
    {"command": "set", "path": "/Sheet1/B5", "props": {"value": "24", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/C5", "props": {"value": "1", "type": "number", "halign": "center", **B}},
    {"command": "set", "path": "/Sheet1/D5", "props": {"value": "201000", "type": "number", "numFmt": "$#,##0", **B}},
    {"command": "set", "path": "/Sheet1/A6", "props": {"value": "Total", **T}},
    {"command": "set", "path": "/Sheet1/B6", "props": {"formula": "=SUM(B2:B5)", "halign": "center", **T}},
    {"command": "set", "path": "/Sheet1/C6", "props": {"formula": "=SUM(C2:C5)", "halign": "center", **T}},
    {"command": "set", "path": "/Sheet1/D6", "props": {"formula": "=SUM(D2:D5)", "numFmt": "$#,##0", **T}},
    {"command": "set", "path": "/Sheet1/col[A]", "props": {"width": "18"}},
    {"command": "set", "path": "/Sheet1/col[B]", "props": {"width": "20"}},
    {"command": "set", "path": "/Sheet1/col[C]", "props": {"width": "14"}},
    {"command": "set", "path": "/Sheet1/col[D]", "props": {"width": "24"}},
])

# Turn 2: Fix Sales open roles (4→5) and budget (298000→312000), refresh totals
batch([
    {"command": "set", "path": "/Sheet1/C3", "props": {"value": "5"}},
    {"command": "set", "path": "/Sheet1/D3", "props": {"value": "312000"}},
    {"command": "set", "path": "/Sheet1/C6", "props": {"formula": "SUM(C2:C5)"}},
    {"command": "set", "path": "/Sheet1/D6", "props": {"formula": "SUM(D2:D5)"}},
])

# Turn 3: Insert Target Headcount column between Open Roles and Monthly Salary Budget
batch([
    {"command": "add", "parent": "/Sheet1", "type": "col", "index": 4},
    {"command": "set", "path": "/Sheet1/D1", "props": {"value": "Target Headcount"}},
    {"command": "set", "path": "/Sheet1/D2", "props": {"formula": "=B2+C2"}},
    {"command": "set", "path": "/Sheet1/D3", "props": {"formula": "=B3+C3"}},
    {"command": "set", "path": "/Sheet1/D4", "props": {"formula": "=B4+C4"}},
    {"command": "set", "path": "/Sheet1/D5", "props": {"formula": "=B5+C5"}},
    {"command": "set", "path": "/Sheet1/D6", "props": {"formula": "=B6+C6"}},
])

subprocess.run(["officecli", "validate", FILE], check=True)
print(f"\nDone: {FILE}")
