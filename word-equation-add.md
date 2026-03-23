# Word: Equation - add

Add a mathematical equation using LaTeX-like syntax, displayed as block or inline.

**Parent:** `/body` (display) or `/body/p[N]` (inline)

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `formula` | **(required)** | LaTeX-like formula |
| `mode` | `display` | `display` or `inline` |

## Examples

```bash
# Display equation
officecli add report.docx /body --type equation --prop "formula=E = mc^2"

# Inline equation in a paragraph
officecli add report.docx /body/p[1] --type equation --prop "formula=\\frac{a}{b}" --prop mode=inline
```

---
*Based on OfficeCLI v1.0.19*
