# add - PowerPoint (.pptx)

Addable element types in PowerPoint documents.

## Element Types

| Type | Aliases | Parent | Reference |
|------|---------|--------|-----------|
| `slide` | - | `/` | [PPT-Slide-Add](ppt-slide-add) |
| `shape` | `textbox` | `/slide[N]` | [PPT-Shape-Add](ppt-shape-add) |
| `picture` | `image`, `img` | `/slide[N]` | [PPT-Picture-Add](ppt-picture-add) |
| `chart` | - | `/slide[N]` | [PPT-Chart-Add](ppt-chart-add) |
| `table` | - | `/slide[N]` | [PPT-Table-Add](ppt-table-add) |
| `row` | `tr` | `/slide[N]/table[M]` | [PPT-Table-Add](ppt-table-add) |
| `connector` | `connection`, `line` | `/slide[N]` | [PPT-Connector-Add](ppt-connector-add) |
| `group` | - | `/slide[N]` | [PPT-Group-Add](ppt-group-add) |
| `video` | `audio`, `media` | `/slide[N]` | [PPT-Video-Add](ppt-video-add) |
| `equation` | `formula`, `math` | `/slide[N]` | [PPT-Equation-Add](ppt-equation-add) |
| `notes` | - | `/slide[N]` | [PPT-Notes-Add](ppt-notes-add) |
| `paragraph` | `para` | `/slide[N]/shape[M]` | [PPT-Paragraph-Add](ppt-paragraph-add) |
| `run` | - | `/slide[N]/shape[M]`, `/slide[N]/shape[M]/paragraph[P]` | [PPT-Run-Add](ppt-run-add) |
| `zoom` | `slidezoom`, `slide-zoom` | `/slide[N]` | [PPT-Zoom-Add](ppt-zoom-add) |

## Position by DOM Path

Use `--after` or `--before` with a DOM path to insert relative to a sibling:

```bash
# Insert a slide after slide 1
officecli add slides.pptx / --type slide --after /slide[1]

# Insert a shape before an existing shape
officecli add slides.pptx /slide[1] --type shape --before /slide[1]/shape[2] --prop text="Before shape 2"
```

## Text-Anchored Insert (--after find:X / --before find:X)

Insert a `run` at a text-matched position within a shape. Only inline insertion (`run` type) is supported — block types (shape, table, etc.) cannot use `find:` anchoring and will result in an error.

```bash
# Insert run after matched text
officecli add slides.pptx '/slide[1]/shape[1]' --type run --after find:weather --prop "text= (sunny)"

# Insert before matched text
officecli add slides.pptx '/slide[1]/shape[1]' --type run --before find:weather --prop "text=["

# Regex positioning
officecli add slides.pptx '/slide[1]/shape[1]' --type run --after 'find:\d+' --prop regex=true --prop text=!
```

## See Also

- [add](command-add) - Command syntax
- [PowerPoint Reference](powerpoint-reference) - All PowerPoint elements

---
*Based on OfficeCLI v1.0.35*
