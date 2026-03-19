# PowerPoint: Slide - Add

Add new slides to a presentation with optional layout, title, and background.

**Path:** `/` (parent)

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `title` | - | Title text |
| `text` | - | Content text |
| `layout` | default | Layout name, type, or 1-based index |
| `background` | - | Background (see [Slide-Set](ppt-slide-set) for format) |

Layout types: `title`, `blank`, `twoContent`, `titleOnly`, `titleContent`, `section`, `comparison`

## Examples

```bash
# Add title slide
officecli add slides.pptx / --type slide --prop title="Quarterly Review" --prop layout=title

# Add blank slide
officecli add slides.pptx / --type slide --prop layout=blank

# Add slide with background
officecli add slides.pptx / --type slide --prop layout=blank --prop background=1A1A2E

# Insert at position
officecli add slides.pptx / --type slide --prop layout=titleOnly --index 0

# Add with title and body text
officecli add slides.pptx / --type slide --prop title="Welcome" --prop text="Hello world"
```

---
*Based on OfficeCli v1.0.7*
