# add - Word (.docx)

Addable element types in Word documents.

## Element Types

| Type | Aliases | Parent | Reference |
|------|---------|--------|-----------|
| `paragraph` | `p` | `/body`, headers, cells | [Word-Paragraph-Add](word-paragraph-add) |
| `run` | `r` | `/body/p[N]` | [Word-Run-Add](word-run-add) |
| `table` | `tbl` | `/body` | [Word-Table-Add](word-table-add) |
| `row` | `tr` | `/body/tbl[N]` | [Word-Table-Add](word-table-add) |
| `cell` | `tc` | `/body/tbl[N]/tr[M]` | [Word-Table-Add](word-table-add) |
| `picture` | `image`, `img` | `/body`, `/body/p[N]` | [Word-Picture-Add](word-picture-add) |
| `chart` | - | `/body` | [Word-Chart-Add](word-chart-add) |
| `equation` | `formula`, `math` | `/body`, `/body/p[N]` | [Word-Equation-Add](word-equation-add) |
| `hyperlink` | `link` | `/body/p[N]` | [Word-Hyperlink-Add](word-hyperlink-add) |
| `comment` | - | `/body/p[N]` | [Word-Comment-Add](word-comment-add) |
| `bookmark` | - | `/body/p[N]` | [Word-Bookmark-Add](word-bookmark-add) |
| `section` | `sectionBreak` | `/body` | [Word-Section-Add](word-section-add) |
| `footnote` | - | `/body/p[N]` | [Word-Footnote-Add](word-footnote-add) |
| `endnote` | - | `/body/p[N]` | [Word-Footnote-Add](word-footnote-add) |
| `toc` | `tableOfContents` | `/body` | [Word-TOC-Add](word-toc-add) |
| `header` | - | `/` | [Word-Header-Footer-Add](word-header-footer-add) |
| `footer` | - | `/` | [Word-Header-Footer-Add](word-header-footer-add) |
| `watermark` | - | `/` | [Word-Watermark-Add](word-watermark-add) |
| `style` | - | `/styles` | [Word-Style-Add](word-style-add) |
| `field` | `pagenum`, `pagenumber`, `numpages`, `date` | `/body/p[N]`, `/body` | [Word-Field-Add](word-field-add) |
| `pagebreak`/`break` | `columnbreak` | `/body/p[N]`, `/body` | [Word-Break-Add](word-break-add) |
| `sdt` | `contentcontrol` | `/body`, `/body/p[N]` | [Word-SDT-Add](word-sdt-add) |
| `formfield` | `ff` | `/body` | [Word-FormField](word-formfield) |

## See Also

- [add](command-add) - Command syntax
- [Word Reference](word-reference) - All Word elements

---
*Based on OfficeCLI v1.0.28*
