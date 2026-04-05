# add - Excel (.xlsx)

Addable element types in Excel documents.

## Element Types

| Type | Aliases | Parent | Reference |
|------|---------|--------|-----------|
| `sheet` | - | `/` | [Excel-Sheet-Add](excel-sheet-add) |
| `cell` | - | `/{SheetName}` | [Excel-Cell-Add](excel-cell-add) |
| `row` | - | `/{SheetName}` | [Excel-Cell-Add](excel-cell-add) |
| `validation` | `datavalidation` | `/{SheetName}` | [Excel-Validation-Add](excel-validation-add) |
| `table` | `listobject` | `/{SheetName}` | [Excel-Table-Add](excel-table-add) |
| `comment` | `note` | `/{SheetName}` | [Excel-Comment-Add](excel-comment-add) |
| `namedrange` | `definedname` | `/` | [Excel-NamedRange-Add](excel-namedrange-add) |
| `picture` | `image` | `/{SheetName}` | [Excel-Picture-Add](excel-picture-add) |
| `chart` | - | `/{SheetName}` | [Excel-Chart-Add](excel-chart-add) |
| `databar` | `conditionalformatting` | `/{SheetName}` | [Excel-ConditionalFormatting-Add](excel-conditionalformatting-add) |
| `colorscale` | - | `/{SheetName}` | [Excel-ConditionalFormatting-Add](excel-conditionalformatting-add) |
| `iconset` | - | `/{SheetName}` | [Excel-ConditionalFormatting-Add](excel-conditionalformatting-add) |
| `formulacf` | - | `/{SheetName}` | [Excel-ConditionalFormatting-Add](excel-conditionalformatting-add) |
| `autofilter` | - | `/{SheetName}` | [Excel-AutoFilter-Add](excel-autofilter-add) |
| `pivottable` | `pivot` | `/{SheetName}` | [Excel-PivotTable-Add](excel-pivottable-add) |
| `shape` | - | `/{SheetName}` | [Excel-Shape-Add](excel-shape-add) |
| `textbox` | - | `/{SheetName}` | [Excel-Shape-Add](excel-shape-add) |
| `sparkline` | - | `/{SheetName}` | [Excel-Sparkline-Add](excel-sparkline-add) |
| `csv` | `tsv` | `/{SheetName}` | Import CSV/TSV data (see [Command Reference](command-reference)) |

## See Also

- [add](command-add) - Command syntax
- [Excel Reference](excel-reference) - All Excel elements

---
*Based on OfficeCLI v1.0.36*
