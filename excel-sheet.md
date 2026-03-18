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

```bash
officecli set data.xlsx /Sheet1 --prop freeze=A2
officecli set data.xlsx /Sheet1 --prop freeze=B2
officecli set data.xlsx /Sheet1 --prop freeze=none
```

## remove

```bash
officecli remove data.xlsx /Sheet2
```

---
*Based on OfficeCli v1.0.6*
