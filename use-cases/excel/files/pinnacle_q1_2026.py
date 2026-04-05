#!/usr/bin/env python3
"""Pinnacle Industries Q1 2026 Budget vs. Actuals — OfficeCLI use case script."""

import json
import subprocess
import tempfile
import os

FILE = "pinnacle_q1_2026.xlsx"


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


def dept_sheet(name, add_sheet, categories, budget, actual):
    cmds = []
    if add_sheet:
        cmds.append({"command": "add", "parent": "/", "type": "sheet", "props": {"name": name}})
    else:
        cmds.append({"command": "set", "path": "/Sheet1", "props": {"name": name}})

    for col, label in [("A", "Department"), ("B", "Category"), ("C", "Budgeted Amount"), ("D", "Actual Amount"), ("E", "Variance")]:
        cmds.append({"command": "set", "path": f"/{name}/{col}1", "props": {"value": label}})

    for i, (cat, b, a) in enumerate(zip(categories, budget, actual), start=2):
        cmds += [
            {"command": "set", "path": f"/{name}/A{i}", "props": {"value": name}},
            {"command": "set", "path": f"/{name}/B{i}", "props": {"value": cat}},
            {"command": "set", "path": f"/{name}/C{i}", "props": {"value": b}},
            {"command": "set", "path": f"/{name}/D{i}", "props": {"value": a}},
            {"command": "set", "path": f"/{name}/E{i}", "props": {"formula": f"=D{i}-C{i}"}},
        ]

    t = len(categories) + 2
    cmds += [
        {"command": "set", "path": f"/{name}/A{t}", "props": {"value": "Total"}},
        {"command": "set", "path": f"/{name}/C{t}", "props": {"formula": f"=SUM(C2:C{t-1})"}},
        {"command": "set", "path": f"/{name}/D{t}", "props": {"formula": f"=SUM(D2:D{t-1})"}},
        {"command": "set", "path": f"/{name}/E{t}", "props": {"formula": f"=D{t}-C{t}"}},
    ]
    return cmds, t


subprocess.run(["officecli", "create", FILE], check=True)

# Operations (4 items initially)
cmds, _ = dept_sheet("Operations", False,
    ["Labor", "Materials", "Overhead", "Equipment"],
    [2100000, 850000, 420000, 310000],
    [2205000, 790000, 435000, 298000])
batch(cmds)

# Sales
cmds, _ = dept_sheet("Sales", True,
    ["Salaries", "Travel", "Marketing Support", "Software"],
    [980000, 145000, 200000, 75000],
    [1020000, 178000, 185000, 81000])
batch(cmds)

# R&D
cmds, _ = dept_sheet("R&D", True,
    ["Salaries", "Lab Supplies", "Consulting", "Equipment"],
    [650000, 230000, 180000, 95000],
    [642000, 255000, 160000, 110000])
batch(cmds)

# Admin
cmds, _ = dept_sheet("Admin", True,
    ["Salaries", "Facilities", "IT", "Misc"],
    [430000, 210000, 155000, 60000],
    [445000, 198000, 162000, 73000])
batch(cmds)

# Executive Summary — title at A1, headers at row 3, data rows 4-7, grand total row 8
batch([
    {"command": "add", "parent": "/", "type": "sheet", "props": {"name": "Executive Summary"}},
    {"command": "set", "path": "/Executive Summary/A1", "props": {"value": "Pinnacle Industries - Q1 2026 Budget vs. Actuals"}},
    {"command": "set", "path": "/Executive Summary/A3", "props": {"value": "Department"}},
    {"command": "set", "path": "/Executive Summary/B3", "props": {"value": "Total Budget"}},
    {"command": "set", "path": "/Executive Summary/C3", "props": {"value": "Total Actuals"}},
    {"command": "set", "path": "/Executive Summary/D3", "props": {"value": "Total Variance"}},
    {"command": "set", "path": "/Executive Summary/A4", "props": {"value": "Operations"}},
    {"command": "set", "path": "/Executive Summary/B4", "props": {"formula": "=Operations!C6"}},
    {"command": "set", "path": "/Executive Summary/C4", "props": {"formula": "=Operations!D6"}},
    {"command": "set", "path": "/Executive Summary/D4", "props": {"formula": "=Operations!E6"}},
    {"command": "set", "path": "/Executive Summary/A5", "props": {"value": "Sales"}},
    {"command": "set", "path": "/Executive Summary/B5", "props": {"formula": "=Sales!C6"}},
    {"command": "set", "path": "/Executive Summary/C5", "props": {"formula": "=Sales!D6"}},
    {"command": "set", "path": "/Executive Summary/D5", "props": {"formula": "=Sales!E6"}},
    {"command": "set", "path": "/Executive Summary/A6", "props": {"value": "R&D"}},
    {"command": "set", "path": "/Executive Summary/B6", "props": {"formula": "='R&D'!C6"}},
    {"command": "set", "path": "/Executive Summary/C6", "props": {"formula": "='R&D'!D6"}},
    {"command": "set", "path": "/Executive Summary/D6", "props": {"formula": "='R&D'!E6"}},
    {"command": "set", "path": "/Executive Summary/A7", "props": {"value": "Admin"}},
    {"command": "set", "path": "/Executive Summary/B7", "props": {"formula": "=Admin!C6"}},
    {"command": "set", "path": "/Executive Summary/C7", "props": {"formula": "=Admin!D6"}},
    {"command": "set", "path": "/Executive Summary/D7", "props": {"formula": "=Admin!E6"}},
    {"command": "set", "path": "/Executive Summary/A8", "props": {"value": "Grand Total"}},
    {"command": "set", "path": "/Executive Summary/B8", "props": {"formula": "=SUM(B4:B7)"}},
    {"command": "set", "path": "/Executive Summary/C8", "props": {"formula": "=SUM(C4:C7)"}},
    {"command": "set", "path": "/Executive Summary/D8", "props": {"formula": "=SUM(D4:D7)"}},
])

# Chart
batch([{
    "command": "add", "parent": "/Executive Summary", "type": "chart",
    "props": {
        "chartType": "column",
        "title": "Q1 2026 Budget vs. Actuals by Department",
        "series1.name": "Total Budget",
        "series1.values": "'Executive Summary'!B4:B7",
        "series1.categories": "'Executive Summary'!A4:A7",
        "series2.name": "Total Actuals",
        "series2.values": "'Executive Summary'!C4:C7",
        "catTitle": "Department",
        "x": 0, "y": 10, "width": 10, "height": 20,
    },
}])

# Insert Utilities row on Operations between Overhead(row4) and Equipment(row5)
batch([
    {"command": "add", "parent": "/Operations", "type": "row", "index": 5},
    {"command": "set", "path": "/Operations/A5", "props": {"value": "Operations"}},
    {"command": "set", "path": "/Operations/B5", "props": {"value": "Utilities"}},
    {"command": "set", "path": "/Operations/C5", "props": {"value": 95000}},
    {"command": "set", "path": "/Operations/D5", "props": {"value": 102000}},
    {"command": "set", "path": "/Operations/E5", "props": {"formula": "=D5-C5"}},
    # Total row shifted from 6 to 7
    {"command": "set", "path": "/Operations/C7", "props": {"formula": "=SUM(C2:C6)"}},
    {"command": "set", "path": "/Operations/D7", "props": {"formula": "=SUM(D2:D6)"}},
    {"command": "set", "path": "/Operations/E7", "props": {"formula": "=D7-C7"}},
    # Update Executive Summary refs
    {"command": "set", "path": "/Executive Summary/B4", "props": {"formula": "=Operations!C7"}},
    {"command": "set", "path": "/Executive Summary/C4", "props": {"formula": "=Operations!D7"}},
    {"command": "set", "path": "/Executive Summary/D4", "props": {"formula": "=Operations!E7"}},
    # Refresh Grand Total
    {"command": "set", "path": "/Executive Summary/B8", "props": {"formula": "=SUM(B4:B7)"}},
    {"command": "set", "path": "/Executive Summary/C8", "props": {"formula": "=SUM(C4:C7)"}},
    {"command": "set", "path": "/Executive Summary/D8", "props": {"formula": "=SUM(D4:D7)"}},
])

# Analyst Notes at row 11
batch([
    {"command": "set", "path": "/Executive Summary/A11", "props": {"value": "Analyst Notes", "bold": True}},
    {"command": "set", "path": "/Executive Summary/A12", "props": {"value": ""}},
    {"command": "set", "path": "/Executive Summary/A13", "props": {"value": ""}},
    {"command": "set", "path": "/Executive Summary/A14", "props": {"value": ""}},
    {"command": "set", "path": "/Executive Summary/A15", "props": {"value": ""}},
])

subprocess.run(["officecli", "validate", FILE], check=True)
print(f"\nDone: {FILE}")
