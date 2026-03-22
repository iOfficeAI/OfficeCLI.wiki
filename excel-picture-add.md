# Excel: Picture - add

Add an embedded image to a worksheet.

**Path:** `/{SheetName}`

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `path` / `src` | *(required)* | Path to image file (PNG, JPEG, GIF, BMP) |
| `x` | `0` | Horizontal position (EMU or column index) |
| `y` | `0` | Vertical position (EMU or row index) |
| `width` | `5` | Image width (EMU or pixels) |
| `height` | `5` | Image height (EMU or pixels) |
| `alt` | | Alt text description |

## Examples

```bash
officecli add data.xlsx /Sheet1 --type picture --prop path=logo.png --prop x=1 --prop y=1
officecli add data.xlsx /Sheet1 --type picture --prop path=chart.png --prop x=5 --prop y=10 --prop width=400 --prop height=300
officecli add data.xlsx /Sheet1 --type picture --prop path=photo.jpg --prop x=0 --prop y=0 --prop alt="Company Logo"
```

---
*Based on OfficeCLI v1.0.15*
