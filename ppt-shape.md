# PowerPoint: Shape

Shapes and text boxes on slides.

**Path:** `/slide[N]/shape[M]`

## Operations

- [get](ppt-shape-get) - Returned attributes and output format

- [add](ppt-shape-add) - Add shapes with text, fill, position
- [set](ppt-shape-set) - Modify shape properties, animation

## get

```bash
officecli get slides.pptx /slide[1]/shape[1]
officecli get slides.pptx /slide[1]/shape[1] --depth 2
```

## query

Selectors: `shape`, `textbox`, `title`

| Attribute | Description |
|-----------|-------------|
| `font`/`font!=` | Font name |
| `title` | Is title shape |

Pseudo: `:contains("text")`

```bash
officecli query slides.pptx 'shape:contains("Revenue")'
officecli query slides.pptx "title"
officecli query slides.pptx "shape[font!=Calibri]"
```

## remove

```bash
officecli remove slides.pptx /slide[1]/shape[2]
```

## move

```bash
officecli move slides.pptx /slide[1]/shape[3] --to /slide[2]
```

## copy

```bash
officecli add slides.pptx /slide[2] --from /slide[1]/shape[1]
```

---
*Based on OfficeCLI v1.0.39*
