# Excel: Chart

Embedded charts for data visualization.

**Path:** `/{SheetName}/chart[N]`

## Operations

- [get](excel-chart-get) - Returned attributes and output format

- [add](excel-chart-add) - Add a chart (column, bar, line, pie, combo, etc.)
- [set](excel-chart-set) - Modify chart title, type, legend, and size

## get

```bash
officecli get data.xlsx /Sheet1/chart[1]
officecli get data.xlsx /Sheet1/chart[2]
```

## remove

```bash
officecli remove data.xlsx /Sheet1/chart[1]
```

---
*Based on OfficeCLI v1.0.17*
