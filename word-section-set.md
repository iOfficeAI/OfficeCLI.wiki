# Word: Section - set

Modify section page layout, orientation, and margins.

**Path:** `/section[N]`

## Properties

| Property | Accepted Values | Description |
|----------|----------------|-------------|
| `type` | `continuous`, `evenPage`/`even`, `oddPage`/`odd`, `nextPage` | Break type |
| `pageWidth` | twips | Width |
| `pageHeight` | twips | Height |
| `orientation` | `landscape`, `portrait` | Orientation |
| `marginTop/Bottom/Left/Right` | twips | Margins |

## Examples

```bash
officecli set report.docx /section[2] --prop orientation=landscape --prop pageWidth=15840 --prop pageHeight=12240
```

---
*Based on OfficeCli v1.0.6*
