# Word: Header/Footer - add

Add page headers and footers with support for default, first-page, and even-page variants.

**Parent:** `/` (document root)

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `text` | (empty) | Content |
| `type` | `default` | `default`, `first`, `even` |
| `font`, `size`, `bold`, `italic`, `color` | - | Formatting |
| `alignment` | - | Alignment |

## Examples

```bash
# Add a header
officecli add report.docx / --type header --prop text="Company Name" --prop alignment=center --prop bold=true

# Add a different first-page header
officecli add report.docx / --type header --prop text="Title Page" --prop type=first

# Add a footer
officecli add report.docx / --type footer --prop text="Page Footer" --prop alignment=right --prop size=9
```

---
*Based on OfficeCLI v1.0.12*
