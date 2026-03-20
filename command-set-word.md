# set - Word (.docx)

Settable elements in Word documents.

## Elements

| Element | Path | Reference |
|---------|------|-----------|
| Document Root | `/` | [Word-Document-Set](word-document-set) |
| Paragraph | `/body/p[N]` | [Word-Paragraph-Set](word-paragraph-set) |
| Run | `/body/p[N]/r[M]` | [Word-Run-Set](word-run-set) |
| Table / Row / Cell | `/body/tbl[N]` | [Word-Table-Set](word-table-set) |
| Header / Footer | `/header[N]`, `/footer[N]` | [Word-Header-Footer-Set](word-header-footer-set) |
| Watermark | `/watermark` | [Word-Watermark-Set](word-watermark-set) |
| Section | `/section[N]` | [Word-Section-Set](word-section-set) |
| Bookmark | `/bookmark[Name]` | [Word-Bookmark-Set](word-bookmark-set) |
| Footnote / Endnote | `/footnote[N]`, `/endnote[N]` | [Word-Footnote](word-footnote) |
| TOC | `/toc[N]` | [Word-TOC](word-toc) |
| Style | `/styles/{StyleId}` | [Word-Style-Set](word-style-set) |
| Chart | `/chart[N]` | [Word-Chart-Set](word-chart-set) |

## See Also

- [set](command-set) - Command syntax
- [Word Reference](word-reference) - All Word elements

---
*Based on OfficeCli v1.0.10*
