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

## Position by DOM Path

Use `--after` or `--before` with a DOM path to insert relative to a sibling:

```bash
# Insert a paragraph after the 2nd paragraph
officecli add doc.docx /body --type paragraph --after /body/p[2] --prop text="Inserted"

# Insert a paragraph before the first table
officecli add doc.docx /body --type paragraph --before /body/tbl[1] --prop text="Table intro"
```

## Text-Anchored Insert with `--after find:X` / `--before find:X`

Insert elements at a text-matched position within a paragraph. Use `--after find:X` or `--before find:X` to locate the insertion point by matching text content.

- **Inline types** (`run`, `image`, `hyperlink`, `bookmark`, `field`) are inserted within the paragraph, adjacent to the matched text.
- **Block types** (`table`, `paragraph`, `section`, `break`) cause the paragraph to split at the match point; the new block element is inserted between the resulting halves.
- Add `--prop regex=true` for regex matching.

### Examples

```bash
# Insert a run after the text "weather" in paragraph 1
officecli add doc.docx '/body/p[1]' --type run --after find:weather --prop "text= (sunny)"

# Insert a run before the text "weather"
officecli add doc.docx '/body/p[1]' --type run --before find:weather --prop "text=["

# Insert a table after a sentence (splits the paragraph)
officecli add doc.docx '/body/p[1]' --type table --after "find:first sentence." --prop rows=2 --prop cols=2

# Regex: insert after the first number sequence
officecli add doc.docx '/body/p[1]' --type run --after 'find:\d+' --prop regex=true --prop "text= (new high)"
```

## See Also

- [add](command-add) - Command syntax
- [Word Reference](word-reference) - All Word elements

---
*Based on OfficeCLI v1.0.34*
