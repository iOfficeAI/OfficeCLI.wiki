# Excel: Table

Table (ListObject) management for structured data ranges.

**Path:** `/{SheetName}/table[N]` or `/{SheetName}/table[Name]`

## Operations

- [add](excel-table-add) - Add a table with style and structure options
- [set](excel-table-set) - Modify table properties

## get

```bash
officecli get data.xlsx /Sheet1/table[1]
officecli get data.xlsx /Sheet1/table[SalesData]
```

## query

```bash
officecli query data.xlsx "/Sheet1/table[*]"
officecli query data.xlsx "/Sheet1/table[style=TableStyleMedium2]"
```

## remove

```bash
officecli remove data.xlsx /Sheet1/table[SalesData]
officecli remove data.xlsx /Sheet1/table[1]
```

---
*Based on OfficeCLI v1.0.46*
