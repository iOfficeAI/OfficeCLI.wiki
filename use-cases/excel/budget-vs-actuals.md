# Use Cases: Excel — Finance & Budget Reporting

Real-world scenarios for building multi-sheet financial reports with OfficeCLI.

---

### Build a Multi-Department Q1 Budget vs. Actuals Workbook

> **Persona:** Financial Analyst | **Difficulty:** Advanced | **Tags:** `excel` `create` `finance`

Build a five-tab workbook for Pinnacle Industries with per-department budget and actuals detail, a cross-sheet Executive Summary, a comparison chart, and an inline notes section — all without opening Excel.

**User:**
> Hey! I need to put together our Q1 2026 budget vs. actuals report for Pinnacle Industries. We have four departments — Operations, Sales, R&D, and Admin — and I want each one on its own tab. Each tab should have columns for: Department, Category, Budgeted Amount, Actual Amount, and Variance. Can you get that started for me? The budget figures for Operations are: Labor 2,100,000 / Materials 850,000 / Overhead 420,000 / Equipment 310,000. Actuals came in at: Labor 2,205,000 / Materials 790,000 / Overhead 435,000 / Equipment 298,000.

**Agent** creates the workbook, renames Sheet1 to Operations, and populates headers, data rows, variance formulas, and totals in one batch:

<details>
<summary>Show commands (30 commands)</summary>

```bash
officecli create pinnacle_q1_2026.xlsx

officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"set","path":"/Sheet1","props":{"name":"Operations"}},
  {"command":"set","path":"/Operations/A1","props":{"value":"Department","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Operations/B1","props":{"value":"Category","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Operations/C1","props":{"value":"Budgeted Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Operations/D1","props":{"value":"Actual Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Operations/E1","props":{"value":"Variance","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Operations/A2","props":{"value":"Operations"}},
  {"command":"set","path":"/Operations/B2","props":{"value":"Labor"}},
  {"command":"set","path":"/Operations/C2","props":{"value":2100000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D2","props":{"value":2205000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E2","props":{"formula":"=D2-C2","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/A3","props":{"value":"Operations"}},
  {"command":"set","path":"/Operations/B3","props":{"value":"Materials"}},
  {"command":"set","path":"/Operations/C3","props":{"value":850000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D3","props":{"value":790000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E3","props":{"formula":"=D3-C3","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/A4","props":{"value":"Operations"}},
  {"command":"set","path":"/Operations/B4","props":{"value":"Overhead"}},
  {"command":"set","path":"/Operations/C4","props":{"value":420000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D4","props":{"value":435000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E4","props":{"formula":"=D4-C4","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/A5","props":{"value":"Operations"}},
  {"command":"set","path":"/Operations/B5","props":{"value":"Equipment"}},
  {"command":"set","path":"/Operations/C5","props":{"value":310000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D5","props":{"value":298000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E5","props":{"formula":"=D5-C5","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/A6","props":{"value":"Totals","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Operations/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E6","props":{"formula":"=SUM(E2:E5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'
```

</details>

**User:**
> Great, that looks right for Operations. Now let me give you Sales: Budget — Salaries 980,000 / Travel 145,000 / Marketing Support 200,000 / Software 75,000. Actuals — Salaries 1,020,000 / Travel 178,000 / Marketing Support 185,000 / Software 81,000. And R&D: Budget — Salaries 650,000 / Lab Supplies 230,000 / Consulting 180,000 / Equipment 95,000. Actuals — Salaries 642,000 / Lab Supplies 255,000 / Consulting 160,000 / Equipment 110,000. And finally Admin: Budget — Salaries 430,000 / Facilities 210,000 / IT 155,000 / Misc 60,000. Actuals — Salaries 445,000 / Facilities 198,000 / IT 162,000 / Misc 73,000.

**Agent** adds the three remaining department sheets in separate batches:

<details>
<summary>Show commands (90 commands across 3 batches)</summary>

```bash
# Sales sheet
officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"add","parent":"/","type":"sheet","props":{"name":"Sales"}},
  {"command":"set","path":"/Sales/A1","props":{"value":"Department","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sales/B1","props":{"value":"Category","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sales/C1","props":{"value":"Budgeted Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sales/D1","props":{"value":"Actual Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sales/E1","props":{"value":"Variance","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Sales/A2","props":{"value":"Sales"}},
  {"command":"set","path":"/Sales/B2","props":{"value":"Salaries"}},
  {"command":"set","path":"/Sales/C2","props":{"value":980000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/D2","props":{"value":1020000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/E2","props":{"formula":"=D2-C2","numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/A3","props":{"value":"Sales"}},
  {"command":"set","path":"/Sales/B3","props":{"value":"Travel"}},
  {"command":"set","path":"/Sales/C3","props":{"value":145000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/D3","props":{"value":178000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/E3","props":{"formula":"=D3-C3","numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/A4","props":{"value":"Sales"}},
  {"command":"set","path":"/Sales/B4","props":{"value":"Marketing Support"}},
  {"command":"set","path":"/Sales/C4","props":{"value":200000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/D4","props":{"value":185000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/E4","props":{"formula":"=D4-C4","numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/A5","props":{"value":"Sales"}},
  {"command":"set","path":"/Sales/B5","props":{"value":"Software"}},
  {"command":"set","path":"/Sales/C5","props":{"value":75000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/D5","props":{"value":81000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/E5","props":{"formula":"=D5-C5","numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/A6","props":{"value":"Totals","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Sales/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Sales/E6","props":{"formula":"=SUM(E2:E5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'

# R&D sheet
officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"add","parent":"/","type":"sheet","props":{"name":"R&D"}},
  {"command":"set","path":"/R&D/A1","props":{"value":"Department","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/R&D/B1","props":{"value":"Category","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/R&D/C1","props":{"value":"Budgeted Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/R&D/D1","props":{"value":"Actual Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/R&D/E1","props":{"value":"Variance","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/R&D/A2","props":{"value":"R&D"}},
  {"command":"set","path":"/R&D/B2","props":{"value":"Salaries"}},
  {"command":"set","path":"/R&D/C2","props":{"value":650000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/D2","props":{"value":642000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/E2","props":{"formula":"=D2-C2","numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/A3","props":{"value":"R&D"}},
  {"command":"set","path":"/R&D/B3","props":{"value":"Lab Supplies"}},
  {"command":"set","path":"/R&D/C3","props":{"value":230000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/D3","props":{"value":255000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/E3","props":{"formula":"=D3-C3","numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/A4","props":{"value":"R&D"}},
  {"command":"set","path":"/R&D/B4","props":{"value":"Consulting"}},
  {"command":"set","path":"/R&D/C4","props":{"value":180000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/D4","props":{"value":160000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/E4","props":{"formula":"=D4-C4","numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/A5","props":{"value":"R&D"}},
  {"command":"set","path":"/R&D/B5","props":{"value":"Equipment"}},
  {"command":"set","path":"/R&D/C5","props":{"value":95000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/D5","props":{"value":110000,"numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/E5","props":{"formula":"=D5-C5","numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/A6","props":{"value":"Totals","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/R&D/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/R&D/E6","props":{"formula":"=SUM(E2:E5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'

# Admin sheet
officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"add","parent":"/","type":"sheet","props":{"name":"Admin"}},
  {"command":"set","path":"/Admin/A1","props":{"value":"Department","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Admin/B1","props":{"value":"Category","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Admin/C1","props":{"value":"Budgeted Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Admin/D1","props":{"value":"Actual Amount","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Admin/E1","props":{"value":"Variance","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Admin/A2","props":{"value":"Admin"}},
  {"command":"set","path":"/Admin/B2","props":{"value":"Salaries"}},
  {"command":"set","path":"/Admin/C2","props":{"value":430000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/D2","props":{"value":445000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/E2","props":{"formula":"=D2-C2","numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/A3","props":{"value":"Admin"}},
  {"command":"set","path":"/Admin/B3","props":{"value":"Facilities"}},
  {"command":"set","path":"/Admin/C3","props":{"value":210000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/D3","props":{"value":198000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/E3","props":{"formula":"=D3-C3","numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/A4","props":{"value":"Admin"}},
  {"command":"set","path":"/Admin/B4","props":{"value":"IT"}},
  {"command":"set","path":"/Admin/C4","props":{"value":155000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/D4","props":{"value":162000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/E4","props":{"formula":"=D4-C4","numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/A5","props":{"value":"Admin"}},
  {"command":"set","path":"/Admin/B5","props":{"value":"Misc"}},
  {"command":"set","path":"/Admin/C5","props":{"value":60000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/D5","props":{"value":73000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/E5","props":{"formula":"=D5-C5","numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/A6","props":{"value":"Totals","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Admin/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Admin/E6","props":{"formula":"=SUM(E2:E5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'
```

</details>

**User:**
> Perfect. Now I need a summary tab — call it "Executive Summary" — that pulls the totals from each department tab automatically. So it should show each department as a row, with their total budget, total actuals, and total variance. And then a grand total row at the bottom for the whole company. Can you set that up so the numbers come from the department sheets rather than being typed in manually?

**Agent** adds the Executive Summary sheet wired to each department's totals row via cross-sheet formulas:

<details>
<summary>Show commands (25 commands)</summary>

```bash
officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"add","parent":"/","type":"sheet","props":{"name":"Executive Summary"}},
  {"command":"set","path":"/Executive Summary/A1","props":{"value":"Department","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Executive Summary/B1","props":{"value":"Total Budget","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Executive Summary/C1","props":{"value":"Total Actuals","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Executive Summary/D1","props":{"value":"Total Variance","bold":true,"fill":"4472C4","font.color":"FFFFFF","halign":"center"}},
  {"command":"set","path":"/Executive Summary/A2","props":{"value":"Operations"}},
  {"command":"set","path":"/Executive Summary/B2","props":{"formula":"=Operations!C6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C2","props":{"formula":"=Operations!D6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D2","props":{"formula":"=Operations!E6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/A3","props":{"value":"Sales"}},
  {"command":"set","path":"/Executive Summary/B3","props":{"formula":"=Sales!C6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C3","props":{"formula":"=Sales!D6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D3","props":{"formula":"=Sales!E6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/A4","props":{"value":"R&D"}},
  {"command":"set","path":"/Executive Summary/B4","props":{"formula":"=\'R&D\'!C6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C4","props":{"formula":"=\'R&D\'!D6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D4","props":{"formula":"=\'R&D\'!E6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/A5","props":{"value":"Admin"}},
  {"command":"set","path":"/Executive Summary/B5","props":{"formula":"=Admin!C6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C5","props":{"formula":"=Admin!D6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D5","props":{"formula":"=Admin!E6","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/A6","props":{"value":"Grand Total","bold":true,"fill":"D9E1F2"}},
  {"command":"set","path":"/Executive Summary/B6","props":{"formula":"=SUM(B2:B5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'
```

</details>

Note: sheet names containing special characters (like `R&D`) must be quoted with single quotes inside the formula string: `='R&D'!C6`.

**User:**
> This is coming together nicely. One more thing — on the Executive Summary tab, can you add a bar chart right below the summary table? I want it to visually compare the total budgeted vs. total actual for each of the four departments side by side. Label it "Q1 2026 Budget vs. Actuals by Department" and put the department names along the bottom axis.

**Agent** inserts a clustered column chart on the Executive Summary sheet via a batch `--input` file:

```bash
officecli batch pinnacle_q1_2026.xlsx --input chart_commands.json
```

The chart JSON defines two series — Total Budget (`B2:B5`) and Total Actuals (`C2:C5`) — with department names from `A2:A5` as categories, titled "Q1 2026 Budget vs. Actuals by Department".

**User:**
> Almost there! I just realized I forgot a line item on the Operations tab. Can you insert a new row for "Utilities" between Overhead and Equipment? Budget was 95,000 and actual was 102,000. And make sure the totals on that tab — and anything flowing into the Executive Summary — update to include it.

**Agent** inserts the row, extends the Operations totals range, and re-points all three Executive Summary refs from row 6 to row 7:

<details>
<summary>Show commands (15 commands)</summary>

```bash
officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"add","parent":"/Operations","type":"row","index":5},
  {"command":"set","path":"/Operations/A5","props":{"value":"Operations"}},
  {"command":"set","path":"/Operations/B5","props":{"value":"Utilities"}},
  {"command":"set","path":"/Operations/C5","props":{"value":95000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D5","props":{"value":102000,"numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E5","props":{"formula":"=D5-C5","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/C7","props":{"formula":"=SUM(C2:C6)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/D7","props":{"formula":"=SUM(D2:D6)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Operations/E7","props":{"formula":"=SUM(E2:E6)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/B2","props":{"formula":"=Operations!C7","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C2","props":{"formula":"=Operations!D7","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D2","props":{"formula":"=Operations!E7","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/B6","props":{"formula":"=SUM(B2:B5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/C6","props":{"formula":"=SUM(C2:C5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}},
  {"command":"set","path":"/Executive Summary/D6","props":{"formula":"=SUM(D2:D5)","bold":true,"fill":"D9E1F2","numFmt":"#,##0"}}
]'
```

</details>

Inserting a row shifts the old totals row from 6 to 7. Re-setting the `SUM` ranges and the Executive Summary cross-sheet references in the same batch keeps everything consistent.

**User:**
> Looks great. Last thing — can you add a small notes section at the bottom of the Executive Summary tab? Just a header that says "Analyst Notes" and then a few blank lines where I can type in my commentary before I send this to the CFO. Nothing fancy, just some space to write.

**Agent** appends the notes section two rows below the summary table:

```bash
officecli batch pinnacle_q1_2026.xlsx --commands '[
  {"command":"set","path":"/Executive Summary/A9","props":{"value":"Analyst Notes","bold":true}},
  {"command":"set","path":"/Executive Summary/A10","props":{"value":""}},
  {"command":"set","path":"/Executive Summary/A11","props":{"value":""}},
  {"command":"set","path":"/Executive Summary/A12","props":{"value":""}},
  {"command":"set","path":"/Executive Summary/A13","props":{"value":""}}
]'
```

**Result:**

![Q1 2026 Budget vs. Actuals — Executive Summary tab](files/budget-screenshot.png)

**Download:** [pinnacle_q1_2026.xlsx](files/pinnacle_q1_2026.xlsx) · [pinnacle_q1_2026.py](files/pinnacle_q1_2026.py)

**See also:** [Add a Sheet](command-add) · [Sheet Properties](excel-sheet) · [Set Cell Values](excel-cell-set) · [Batch Commands](command-batch) · [Add a Chart](command-chart) · [Cross-Sheet Formulas](excel-formulas)

---
*Based on OfficeCLI v1.0.34*
