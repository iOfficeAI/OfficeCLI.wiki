# Excel: Chart

Embedded charts for data visualization.

**Path:** `/{SheetName}/chart[N]`

## Operations

- [get](excel-chart-get) - Returned attributes and output format

- [add](excel-chart-add) - Add a chart (column, bar, line, pie, combo, etc.)
- [set](excel-chart-set) - Modify chart title, type, legend, and size

## Chart types with dedicated pages

Charts fall into two families with substantially different vocabularies:
**regular cChart** (column / bar / line / pie / area / scatter / bubble /
radar / stock / combo / waterfall) and **extended cx:chart** (histogram /
funnel / treemap / sunburst / boxWhisker). The shared vocabulary lives in
[add](excel-chart-add) and [set](excel-chart-set), but each type also has
type-specific knobs that deserve their own page.

- [histogram](excel-chart-histogram) — cx extended chart with binning
  (`binCount` / `binSize` / `underflowBin` / `overflowBin` /
  `intervalClosed`) plus the full cx styling vocabulary (plot / chart area
  fills and borders, axis scaling, gridline / axis line colors, data
  labels, axis-title typography, shadows, legend font).

More type-specific pages coming; until then use the generic
[add](excel-chart-add) and [set](excel-chart-set) pages plus the
[examples/excel/](https://github.com/quantumworm/office-cli/tree/main/examples/excel)
runnable demos.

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
*Based on OfficeCLI v1.0.43*
