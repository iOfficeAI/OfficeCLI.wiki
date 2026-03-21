# PowerPoint: Chart

Charts and graphs on slides.

**Path:** `/slide[N]/chart[M]`

## Operations

- [get](ppt-chart-get) - Returned attributes and output format

- [add](ppt-chart-add) - Add charts with data, series, and styling
- [set](ppt-chart-set) - Modify title, legend, data labels, position

## get

```bash
officecli get slides.pptx /slide[1]/chart[1]
```

## query

```bash
officecli query slides.pptx "chart"
```

## remove

```bash
officecli remove slides.pptx /slide[1]/chart[1]
```

---
*Based on OfficeCLI v1.0.12*
