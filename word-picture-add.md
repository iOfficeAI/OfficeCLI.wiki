# Word: Picture - add

Add an inline or floating image to the document.

**Parent:** `/body` or `/body/p[N]`

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `path`/`src` | **(required)** | Image file path |
| `width` | `6in` | Width (EMU or units: cm, in, pt, px) |
| `height` | `4in` | Height |
| `alt` | - | Alt text |
| `anchor` | `false` | Floating (vs inline) |
| `wrap` | - | `none`, `square`, `tight`, `through`, `topAndBottom`, `behind`, `inFront` |
| `hPosition`, `vPosition` | - | Position (EMU) |
| `hRelative` | - | `margin`, `page`, `column` |
| `vRelative` | - | `margin`, `page`, `paragraph` |
| `behindText` | `false` | Floating image appears behind text |

## Examples

```bash
# Add inline image
officecli add report.docx /body --type picture --prop path=chart.png --prop width=5in --prop height=3in --prop alt="Sales Chart"

# Add floating image
officecli add report.docx /body --type picture --prop path=logo.png --prop anchor=true --prop wrap=square --prop width=2in --prop height=1in
```

---
*Based on OfficeCLI v1.0.16*
