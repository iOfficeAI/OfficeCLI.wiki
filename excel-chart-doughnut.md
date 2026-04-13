# Excel: Chart - doughnut

A dedicated page for the `doughnut` chart type. Doughnut charts display
proportional data as a ring, with a configurable center hole. Ideal for
KPI dashboards and progress indicators.

**Path:** `/{SheetName}/chart[N]`

See also: [Chart - add](excel-chart-add), [Chart - set](excel-chart-set),
[pie](excel-chart-pie) for the filled variant.

## Doughnut-specific properties

### Hole size

| Property | Default | Notes |
|---|---|---|
| `holeSize` | 50 | Ring thickness as % of radius (0-100) |

```bash
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=doughnut --prop holeSize=75 \
  --prop data="Share:40,30,20,10" --prop categories="A,B,C,D"

# Thin ring for KPI gauge
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=doughnut --prop holeSize=85 \
  --prop data="Status:70,30" --prop categories="Complete,Remaining" \
  --prop colors="4CAF50,E0E0E0"
```

### Shared with pie

Doughnut charts support the same properties as pie charts:

- `explosion` / `explode` — pull slices outward (0-400)
- `series{N}.point{M}.explosion` — per-slice explosion
- `colors` — comma-separated hex colors for slices
- `point{N}.color` — override individual slice color
- `dataLabels` — `true`, `percent`, `value`, `category`, `all`

See [pie](excel-chart-pie) for full details on these properties.

## Examples

```bash
# Basic doughnut
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=doughnut \
  --prop title="Market Share" \
  --prop data="Share:40,30,20,10" \
  --prop categories="A,B,C,D"

# KPI gauge with thin ring
officecli add data.xlsx /Sheet1 --type chart \
  --prop chartType=doughnut \
  --prop title="Completion" \
  --prop data="Progress:85,15" \
  --prop categories="Done,Remaining" \
  --prop holeSize=80 \
  --prop colors="4CAF50,E0E0E0"
```

## HTML preview support

| Feature | Preview | Notes |
|---------|---------|-------|
| Doughnut ring | Yes | Concentric arcs with hole |
| Per-slice colors | Yes | From theme or custom |
| Data labels (%, value) | Yes | Suppressed for slices <5% |
| Explosion | No | Stored in OOXML but not rendered |

## Known quirks

- **Doughnut ignores `labelPos`.** OOXML schema does not allow
  `dLblPos` on doughnut charts; the property is silently skipped.
- **No `firstSliceAngle`.** Unlike pie, doughnut does not support
  first slice rotation.
- **Single series only.** Doughnut charts take one series; multiple
  series are not supported.

## See Also

- [Chart](excel-chart) - Overview
- [pie](excel-chart-pie) - Filled variant (shared properties)

---
*Based on OfficeCLI v1.0.43*
