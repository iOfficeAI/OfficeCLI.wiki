# Word: Header and Footer

Page headers and footers with support for default, first-page, and even-page variants.

**Path:** `/header[N]`, `/footer[N]`

## Operations

- [add](word-header-footer-add) - Add headers and footers
- [set](word-header-footer-set) - Modify header/footer content and formatting

## get

```bash
officecli get report.docx /header[1]
officecli get report.docx /footer[1]
```

## query

```bash
officecli query report.docx "header"
officecli query report.docx "footer"
```

## remove

```bash
officecli remove report.docx /header[1]
```

---
*Based on OfficeCLI v1.0.14*
