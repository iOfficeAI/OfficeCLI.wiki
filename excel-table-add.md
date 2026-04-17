# Excel: Table - add

Add a table (ListObject) for structured data ranges.

**Path:** `/{SheetName}`

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `ref` | *(required)* | Table range (e.g., `A1:D10`) |
| `name` | `Table{N}` | Table name |
| `displayName` | same as `name` | Display name |
| `style` | `TableStyleMedium2` | Table style name |
| `headerRow` | `true` | First row is header |
| `totalRow` | `false` | Show totals row |
| `columns` | | Column names (comma-separated, e.g., `Name,Revenue,Quantity`) |

## Examples

```bash
officecli add data.xlsx /Sheet1 --type table --prop ref=A1:D10 --prop name="SalesData"
officecli add data.xlsx /Sheet1 --type table --prop ref=A1:C5 --prop name="Summary" --prop style=TableStyleLight1 --prop totalRow=true
```

## Name and column sanitization

Excel refuses to open files that violate its table-schema rules, so officecli
normalizes identifiers on add:

- **Table name / displayName parsing as a cell reference** (e.g. `tbl1` parses
  as column TBL row 1 within `A1:XFD1048576`) — auto-suffixed with `_` so it
  no longer looks like a cell reference.
- **Numeric header cells** — the header cell is auto-retyped as `inlineStr`
  so Excel accepts numeric-looking column names (e.g. `"30"`). The tableColumn
  name must match the cell's visible value exactly, so this happens in lockstep.
- **Duplicate column names** — auto-deduplicated with a numeric suffix (e.g.
  `Name`, `Name2`, `Name3`).

Pick unambiguous names like `Table1`, `tbl_1`, `MyTable` to avoid relying on
auto-sanitization.

---
*Based on OfficeCLI v1.0.51*
