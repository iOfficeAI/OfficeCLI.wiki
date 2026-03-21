# remove

Remove an element from the document.

## Synopsis

```
officecli remove <file> <path>
```

## Description

Removes the element at the specified DOM path from the document. The element and all its children are permanently deleted.

## Arguments

| Name | Type | Required | Default | Description |
|------|------|:--------:|---------|-------------|
| `file` | FileInfo | Yes | - | Office document path |
| `path` | string | Yes | - | DOM path of the element to remove (see [Path Reference](path-reference)) |

## Examples

```bash
# Remove a paragraph
officecli remove report.docx /body/p[3]

# Remove a table
officecli remove report.docx /body/tbl[1]

# Remove a table row
officecli remove report.docx /body/tbl[1]/tr[2]

# Remove a run from a paragraph
officecli remove report.docx /body/p[1]/r[2]

# Remove a header
officecli remove report.docx /header[1]

# Remove a bookmark
officecli remove report.docx "/bookmark[MyMark]"

# Remove an Excel sheet (by navigating to it)
officecli remove data.xlsx /Sheet2

# Remove a named range
officecli remove data.xlsx /namedrange[1]

# Remove a data validation
officecli remove data.xlsx /Sheet1/validation[1]

# Remove a PowerPoint slide
officecli remove slides.pptx /slide[3]

# Remove a shape from a slide
officecli remove slides.pptx /slide[1]/shape[2]

# Remove a chart
officecli remove slides.pptx /slide[1]/chart[1]
```

## Notes

- Removing an element shifts subsequent indices. For example, after removing `/body/p[2]`, the former `/body/p[3]` becomes `/body/p[2]`.
- When removing multiple elements, work from highest index to lowest to avoid index shifting issues, or use [batch](command-batch) mode.

## See Also

- [Word](word-reference) / [Excel](excel-reference) / [PPT](powerpoint-reference) - Format references
- [add](command-add) - Add elements
- [move](command-move) - Move elements

---
*Based on OfficeCLI v1.0.11*
