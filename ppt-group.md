# PowerPoint: Group

Group multiple shapes together on a slide.

## Operations

- [add](ppt-group-add) - Group shapes by index
- **set** - Modify group properties
- **get** - Get group attributes

## Set Properties

| Property | Accepted Values | Description |
|----------|----------------|-------------|
| `name` | text | Group name |
| `x`, `y` | EMU or units | Position |
| `width`, `height` | EMU or units | Size |
| `rotation` / `rotate` | degrees | Rotation |
| `link` | URL or `slide[N]` | Hyperlink — accepts URL or in-presentation slide jump |
| `tooltip` | text | Hyperlink tooltip (requires `link`) |
| `ungroup` | `true` | (v1.0.131+) Dissolve the group: promote every member back onto the slide, flattening each transform from the group's child coordinate space to slide-absolute, then remove the empty group. Set-only, terminal (other props on the same command are ignored). A group rotation is reported as unsupported (positions flatten without rotation compensation). |

> **`fill` is rejected.** `p:grpSpPr` does not support fill in OOXML — PowerPoint ignores any fill set on a group. Apply fill to the child shapes instead.

## Get Attributes

| Key | Type | Description |
|-----|------|-------------|
| `x` | integer | Horizontal position (EMU) |
| `y` | integer | Vertical position (EMU) |
| `width` | integer | Width (EMU) |
| `height` | integer | Height (EMU) |
| `zorder` | integer | Z-order position |

## Examples

```bash
# Set group position and size
officecli set slides.pptx /slide[1]/group[1] --prop x=2cm --prop y=3cm --prop width=15cm --prop height=10cm

# Add a hyperlink + tooltip
officecli set slides.pptx /slide[1]/group[1] --prop link=https://example.com --prop tooltip="Open docs"

# Dissolve a group back onto the slide (v1.0.131+)
officecli set slides.pptx /slide[1]/group[1] --prop ungroup=true

# Get group properties
officecli get slides.pptx /slide[1]/group[1]
```

---
*Based on OfficeCLI v1.0.131*
