# Word: Table

Tables in Word documents with rows and cells, supporting styles, borders, merging, and cell-level formatting.

**Path:** `/body/tbl[N]`, `/body/tbl[N]/tr[M]`, `/body/tbl[N]/tr[M]/tc[K]`

## Operations

- [get](word-table-get) - Returned attributes and output format

- [add](word-table-add) - Add tables, rows, and cells
- [set](word-table-set) - Modify table, row, and cell properties

## get

```bash
officecli get report.docx /body/tbl[1]
officecli get report.docx /body/tbl[1] --depth 3
officecli get report.docx /body/tbl[1]/tr[1]/tc[1]
```

## query

```bash
officecli query report.docx "table"
```

## remove

```bash
officecli remove report.docx /body/tbl[1]
officecli remove report.docx /body/tbl[1]/tr[3]
```

---
*Based on OfficeCLI v1.0.64*
