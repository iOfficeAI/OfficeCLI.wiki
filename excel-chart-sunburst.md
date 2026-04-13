# Excel: Chart - sunburst

A dedicated page for the `sunburst` chart type. Sunburst charts are part
of Excel's **cx:chart** (extended chart, Office 2016+) family. They
display hierarchical data as concentric rings where each arc's angle is
proportional to its value.

**Path:** `/{SheetName}/chart[N]`

See also: [Chart - add](excel-chart-add), [Chart - set](excel-chart-set),
[histogram](excel-chart-histogram) for the full shared cx styling
vocabulary.

## Data format

Single series with numeric values. Categories provide segment labels.

```bash
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=sunburst \
  --prop title="Organization Breakdown" \
  --prop series1="Headcount:50,30,20,15,10,8" \
  --prop categories="Engineering,Sales,Marketing,Support,HR,Finance"
```

## Sunburst-specific properties

Sunburst has **no unique properties** beyond the shared cx vocabulary.

## Shared cx styling

Sunburst shares the full cx styling vocabulary with funnel, treemap,
boxWhisker, and histogram. See [funnel](excel-chart-funnel) or
[histogram](excel-chart-histogram) for the complete property list.

## HTML preview support

| Feature | Preview | Notes |
|---------|---------|-------|
| Concentric arcs | Yes | Single ring (simplified) |
| Proportional angles | Yes | Arc angle = value/total |
| Per-segment colors | Yes | Cycled through palette |

**Note:** The HTML preview renders a simplified single-ring view.
Full hierarchical multi-ring rendering is only available in Excel.

## See Also

- [Chart](excel-chart) - Overview
- [treemap](excel-chart-treemap) - Rectangle-based hierarchy
- [pie / doughnut](excel-chart-pie) - Similar ring visualization
- [histogram](excel-chart-histogram) - Full cx styling reference

---
*Based on OfficeCLI v1.0.43*
