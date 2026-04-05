#!/usr/bin/env bash
# Q2 Headcount and Salary Budget Tracker
# Reproduces the full use-case scenario from the OfficeCLI wiki.

set -euo pipefail

# Step 1: Create the workbook
officecli create headcount.xlsx

# Step 2: Populate headers, data rows, and totals in one batch
officecli batch headcount.xlsx --commands '[
  {"command":"set","path":"/Sheet1/A1","props":{"value":"Department","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sheet1/B1","props":{"value":"Current Headcount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sheet1/C1","props":{"value":"Open Roles","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sheet1/D1","props":{"value":"Monthly Salary Budget","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sheet1/A2","props":{"value":"Engineering"}},
  {"command":"set","path":"/Sheet1/B2","props":{"value":52}},
  {"command":"set","path":"/Sheet1/C2","props":{"value":6}},
  {"command":"set","path":"/Sheet1/D2","props":{"value":487000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sheet1/A3","props":{"value":"Sales"}},
  {"command":"set","path":"/Sheet1/B3","props":{"value":31}},
  {"command":"set","path":"/Sheet1/C3","props":{"value":4}},
  {"command":"set","path":"/Sheet1/D3","props":{"value":298000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sheet1/A4","props":{"value":"Marketing"}},
  {"command":"set","path":"/Sheet1/B4","props":{"value":18}},
  {"command":"set","path":"/Sheet1/C4","props":{"value":2}},
  {"command":"set","path":"/Sheet1/D4","props":{"value":164000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sheet1/A5","props":{"value":"Operations"}},
  {"command":"set","path":"/Sheet1/B5","props":{"value":24}},
  {"command":"set","path":"/Sheet1/C5","props":{"value":1}},
  {"command":"set","path":"/Sheet1/D5","props":{"value":201000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sheet1/A6","props":{"value":"Totals","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Sheet1/B6","props":{"formula":"=SUM(B2:B5)","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Sheet1/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Sheet1/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'

# Step 3: Correct Sales row (updated open roles + budget)
officecli batch headcount.xlsx --commands '[
  {"command":"set","path":"/Sheet1/C3","props":{"value":5}},
  {"command":"set","path":"/Sheet1/D3","props":{"value":312000,"numFmt":"#,##0"}}
]'

# Step 4: Insert Target Headcount column between Open Roles and Monthly Salary Budget
officecli batch headcount.xlsx --commands '[
  {"command":"add","parent":"/Sheet1","type":"col","index":4,"props":{"width":22}},
  {"command":"set","path":"/Sheet1/D1","props":{"value":"Target Headcount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sheet1/D2","props":{"formula":"=B2+C2"}},
  {"command":"set","path":"/Sheet1/D3","props":{"formula":"=B3+C3"}},
  {"command":"set","path":"/Sheet1/D4","props":{"formula":"=B4+C4"}},
  {"command":"set","path":"/Sheet1/D5","props":{"formula":"=B5+C5"}},
  {"command":"set","path":"/Sheet1/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Sheet1/E6","props":{"formula":"=SUM(E2:E5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'

# Step 5: Validate
officecli validate headcount.xlsx
