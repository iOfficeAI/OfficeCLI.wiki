# Excel: Sheet

Worksheet management.

**Path:** `/{SheetName}` (e.g., `/Sheet1`, `/Sales Data`)

## Operations

- [get](excel-sheet-get) - Returned attributes and output format

- [add](excel-sheet-add) - Add a new worksheet

## get

```bash
officecli get data.xlsx /Sheet1
officecli get data.xlsx /Sheet1 --depth 2
```

## set

| Property | Accepted Values | Description |
|----------|----------------|-------------|
| `freeze` | cell ref (e.g., `A2`, `B3`) or `none`/`false` | Freeze panes |
| `zoom` / `zoomscale` | 10-400 | Zoom scale percentage |
| `tabColor` / `tab_color` | hex RGB or `none` | Sheet tab color |
| `name` | new sheet name | Rename sheet (updates named range references and formula references across all sheets) |
| `sort` | sort spec | Sort rows: `"COL DIR[, COL DIR ...]"`. Column is a letter (A, B, AA...), direction is `asc` or `desc` (optional, defaults to `asc`). Multi-key: comma-separated. Sheet-level auto-detects the full used range. |
| `sortHeader` | `true`/`false` | Treat the first row as a header (excluded from reorder). Default `false`. Used together with `sort`. |

```bash
officecli set data.xlsx /Sheet1 --prop freeze=A2
officecli set data.xlsx /Sheet1 --prop freeze=B2
officecli set data.xlsx /Sheet1 --prop freeze=none
officecli set data.xlsx /Sheet1 --prop zoom=150
officecli set data.xlsx /Sheet1 --prop tabColor=FF0000
officecli set data.xlsx /Sheet1 --prop tabColor=none
officecli set data.xlsx /Sheet1 --prop name=Revenue

# Sort by column B ascending (default)
officecli set data.xlsx /Sheet1 --prop sort="B"

# Sort by column C descending, with header row excluded
officecli set data.xlsx /Sheet1 --prop sort="C desc" --prop sortHeader=true

# Multi-key sort: department ascending, then salary descending
officecli set data.xlsx /Sheet1 --prop sort="A asc, D desc" --prop sortHeader=true

# Sort a specific range (range-level path)
officecli set data.xlsx /Sheet1/A1:F50 --prop sort="B desc"

# Clear sort state
officecli set data.xlsx /Sheet1 --prop sort=none
```

### Sort notes

- Sort moves sidecar data (hyperlinks, comments, data validations, conditional formatting, drawing anchors) with their rows.
- Ranges containing merged cells or formulas are rejected to prevent data corruption.
- Protected sheets block sort unless `sheetProtection@sort="false"`.
- `merge` and `sort` cannot be combined in the same call.

## remove

```bash
officecli remove data.xlsx /Sheet2
```

---
*Based on OfficeCLI v1.0.48*
