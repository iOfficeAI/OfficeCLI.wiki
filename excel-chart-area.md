# Excel: Chart - area

A dedicated page for the `area` chart type. Area charts are like line
charts with the space between the line and the X axis filled with color,
useful for showing magnitude over time and comparing cumulative totals.

**Path:** `/{SheetName}/chart[N]`

See also: [Chart - add](excel-chart-add), [Chart - set](excel-chart-set).

## Chart type variants

| Type string | Grouping | 3D |
|-------------|----------|-----|
| `area` | Standard (overlapping) | No |
| `areaStacked` | Stacked | No |
| `areaPercentStacked` | PercentStacked (0-100%) | No |
| `area3d` | Standard | Yes |

## Area-specific properties

### Area gradient fill

| Property | Default | Notes |
|---|---|---|
| `areaFill` / `area.fill` | — | Gradient fill: `"C1-C2[:angle]"` |
| `gradient` | — | Per-series gradient |
| `gradients` | — | Per-series gradients (semicolon-separated) |
| `transparency` | 0 | Series transparency (0-100%) |

```bash
# Stacked area with gradient fills
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=areaStacked \
  --prop title="Revenue by Region" \
  --prop data="East:100,200,300;West:80,150,250" \
  --prop categories="Q1,Q2,Q3" \
  --prop transparency=30

# 3D area
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=area3d \
  --prop title="Trends" \
  --prop data="A:10,20,30;B:15,25,35" \
  --prop categories="X,Y,Z" \
  --prop view3d="15,20,30"
```

## HTML preview support

| Feature | Preview | Notes |
|---------|---------|-------|
| Filled area | Yes | Polygon fill |
| Stacked / percent stacked | Yes | Cumulative polygon stacking |
| 3D area | No | Falls back to 2D |

## See Also

- [Chart](excel-chart) - Overview
- [Chart add](excel-chart-add) - Add a chart

---
*Based on OfficeCLI v1.0.43*
