# Use Cases: Excel — HR & Headcount

Real-world scenarios for building HR tracking spreadsheets with OfficeCLI.

---

### Build a Q2 Headcount and Salary Budget Tracker

> **Persona:** HR Specialist | **Difficulty:** Intermediate | **Tags:** `excel` `create` `hr`

Create a department headcount spreadsheet with styled headers, salary budgets, a totals row, and a calculated target headcount column — all without opening Excel.

**Result:**

![Q2 Headcount Tracker](use-cases/excel/files/headcount-q2-screenshot.png)

**Download:** [headcount-q2.xlsx](use-cases/excel/files/headcount-q2.xlsx) · [headcount-q2.py](use-cases/excel/files/headcount-q2.py)

---

**User:**
> Hey, I need to put together a headcount tracking sheet for our Q2 planning meeting next week. We have four departments: Engineering, Sales, Marketing, and Operations. Each department should have columns for current headcount, open roles, and the monthly salary budget. Here's the data I have so far:
> Engineering: 52 employees, 6 open roles, $487,000 monthly budget
> Sales: 31 employees, 4 open roles, $298,000 monthly budget
> Marketing: 18 employees, 2 open roles, $164,000 monthly budget
> Operations: 24 employees, 1 open role, $201,000 monthly budget
> Can you get that into a nice clean spreadsheet? Also add a totals row at the bottom so I can see the company-wide numbers.

**Agent** creates the workbook and populates all headers, data, and totals in one batch:

<details>
<summary>Show commands (29 commands)</summary>

```bash
officecli create headcount-q2.xlsx

officecli batch headcount-q2.xlsx --commands '[
  { "command": "set", "path": "/Sheet1/A1", "props": { "value": "Department",           "bold": "true", "fill": "4472C4", "font.color": "FFFFFF", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/B1", "props": { "value": "Current Headcount",    "bold": "true", "fill": "4472C4", "font.color": "FFFFFF", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/C1", "props": { "value": "Open Roles",           "bold": "true", "fill": "4472C4", "font.color": "FFFFFF", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/D1", "props": { "value": "Monthly Salary Budget","bold": "true", "fill": "4472C4", "font.color": "FFFFFF", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/A2", "props": { "value": "Engineering", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/B2", "props": { "value": "52",  "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/C2", "props": { "value": "6",   "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/D2", "props": { "value": "487000", "type": "number", "numFmt": "$#,##0", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/A3", "props": { "value": "Sales", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/B3", "props": { "value": "31",  "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/C3", "props": { "value": "4",   "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/D3", "props": { "value": "298000", "type": "number", "numFmt": "$#,##0", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/A4", "props": { "value": "Marketing", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/B4", "props": { "value": "18",  "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/C4", "props": { "value": "2",   "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/D4", "props": { "value": "164000", "type": "number", "numFmt": "$#,##0", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/A5", "props": { "value": "Operations", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/B5", "props": { "value": "24",  "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/C5", "props": { "value": "1",   "type": "number", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/D5", "props": { "value": "201000", "type": "number", "numFmt": "$#,##0", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/A6", "props": { "value": "Total", "bold": "true", "fill": "D9E1F2", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/B6", "props": { "formula": "=SUM(B2:B5)", "bold": "true", "fill": "D9E1F2", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/C6", "props": { "formula": "=SUM(C2:C5)", "bold": "true", "fill": "D9E1F2", "halign": "center", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/D6", "props": { "formula": "=SUM(D2:D5)", "bold": "true", "fill": "D9E1F2", "numFmt": "$#,##0", "border.all": "thin" } },
  { "command": "set", "path": "/Sheet1/col[A]", "props": { "width": "18" } },
  { "command": "set", "path": "/Sheet1/col[B]", "props": { "width": "20" } },
  { "command": "set", "path": "/Sheet1/col[C]", "props": { "width": "14" } },
  { "command": "set", "path": "/Sheet1/col[D]", "props": { "width": "24" } }
]'
```

</details>

**User:**
> Oh wait, I just heard back from the Sales director — they actually have 5 open roles, not 4. Can you fix that? And also, their monthly budget went up to $312,000 because we approved two new senior account exec positions.

**Agent** corrects the Sales row and refreshes the SUM totals in one batch:

```bash
officecli batch headcount-q2.xlsx --commands '[
  {"command": "set", "path": "/Sheet1/C3", "props": {"value": "5"}},
  {"command": "set", "path": "/Sheet1/D3", "props": {"value": "312000"}},
  {"command": "set", "path": "/Sheet1/C6", "props": {"formula": "=SUM(C2:C5)"}},
  {"command": "set", "path": "/Sheet1/D6", "props": {"formula": "=SUM(D2:D5)"}}
]'
```

**User:**
> This looks good! One more thing though — can you squeeze in a column between the open roles and the monthly budget? I want to track the target headcount, which is just current employees plus open roles added together. So it should calculate automatically for each row if possible.

**Agent** inserts a column at index 4 and wires up `=B+C` formulas for every row:

```bash
officecli batch headcount-q2.xlsx --commands '[
  {"command": "add", "parent": "/Sheet1", "type": "col", "index": 4},
  {"command": "set", "path": "/Sheet1/D1", "props": {"value": "Target Headcount"}},
  {"command": "set", "path": "/Sheet1/D2", "props": {"formula": "=B2+C2"}},
  {"command": "set", "path": "/Sheet1/D3", "props": {"formula": "=B3+C3"}},
  {"command": "set", "path": "/Sheet1/D4", "props": {"formula": "=B4+C4"}},
  {"command": "set", "path": "/Sheet1/D5", "props": {"formula": "=B5+C5"}},
  {"command": "set", "path": "/Sheet1/D6", "props": {"formula": "=B6+C6"}}
]'
```

After the column insert, the old column D (Monthly Salary Budget) shifts to E automatically, so only the new D cells need to be set.

**See also:** [Set Cell Values](excel-cell-set) · [Add a Column](command-add) · [Batch Commands](command-batch) · [Create a Workbook](command-create)

---
*Based on OfficeCLI v1.0.34*
