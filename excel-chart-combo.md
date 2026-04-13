# Excel: Chart - combo

A dedicated page for the `combo` chart type. Combo charts overlay
multiple chart types (column + line, column + area, etc.) on shared
axes, enabling dual-metric visualizations like "revenue bars with
growth-rate line".

**Path:** `/{SheetName}/chart[N]`

See also: [Chart - add](excel-chart-add), [Chart - set](excel-chart-set).

## Combo-specific properties

### Combo split (creation only)

| Property | Default | Notes |
|---|---|---|
| `comboSplit` | — | Number of series rendered as bars; remaining become lines |

```bash
# First series as bars, second as line
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=combo \
  --prop comboSplit=1 \
  --prop series1="Revenue:100,200,300,400" \
  --prop series2="Growth %:5,8,12,15" \
  --prop categories="Q1,Q2,Q3,Q4"
```

### Combo types (set only)

| Property | Default | Notes |
|---|---|---|
| `comboTypes` / `combo.types` | — | Per-series chart types: comma-separated list |

Rebuilds the entire chart structure to assign each series its own
chart type. Supported per-series types: `column`, `bar`, `line`, `area`.

```bash
# Remap: first two series as columns, third as line
officecli set data.xlsx /Sheet1/chart[1] --prop combotypes="column,column,line"
```

### Secondary axis

Combo charts commonly pair a secondary Y axis for the line series:

```bash
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=combo \
  --prop comboSplit=1 \
  --prop series1="Revenue:100,200,300" \
  --prop series2="Margin %:15,18,22" \
  --prop categories="Q1,Q2,Q3" \
  --prop secondaryAxis=2
```

## Detection

A chart is identified as `combo` when the plot area contains more than
one chart type element (e.g. both `c:barChart` and `c:lineChart`).

## HTML preview support

| Feature | Preview | Notes |
|---------|---------|-------|
| Bar + line overlay | Yes | Composite rendering |
| Shared axes | Yes | |
| Secondary axis | Yes | |

## See Also

- [Chart](excel-chart) - Overview
- [Chart add](excel-chart-add) - Add a chart
- [Chart set](excel-chart-set) - Modify chart properties

---
*Based on OfficeCLI v1.0.43*
