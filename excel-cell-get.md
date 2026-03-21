# Excel: Cell - get

Get cell values, formatting, and row/column properties.

**Path:** `/{SheetName}/A1`, `/{SheetName}/A1:D10`, `/{SheetName}/row[N]`, `/{SheetName}/col[A]`

## Cell Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `value` | any | The cell's display value |
| `type` | string | `Number`, `String`, `SharedString`, `Boolean`, `Error` |
| `formula` | string | Formula expression (e.g., `=SUM(A1:A10)`) |
| `empty` | boolean | Whether the cell is empty |
| `link` | string | Hyperlink URL or internal reference |
| `font.bold` / `bold` | boolean | Bold text |
| `font.italic` / `italic` | boolean | Italic text |
| `font.strike` | boolean | Strikethrough text |
| `font.underline` | string | Underline style |
| `font.color` | string | Font color (`#RRGGBB`) |
| `font.size` | string | Font size with pt suffix (e.g., `"12pt"`) |
| `font.name` | string | Font family name |
| `fill` | string | Background fill color (`#RRGGBB`), or gradient as `"gradient;#C1;#C2;deg"` |
| `border.left` | string | Left border style |
| `border.right` | string | Right border style |
| `border.top` | string | Top border style |
| `border.bottom` | string | Bottom border style |
| `border.left.color` | string | Left border color (hex RGB, FF alpha prefix stripped) |
| `border.right.color` | string | Right border color (hex RGB, FF alpha prefix stripped) |
| `border.top.color` | string | Top border color (hex RGB, FF alpha prefix stripped) |
| `border.bottom.color` | string | Bottom border color (hex RGB, FF alpha prefix stripped) |
| `border.diagonal` | string | Diagonal border style |
| `border.diagonal.color` | string | Diagonal border color (hex RGB, FF alpha prefix stripped) |
| `border.diagonalUp` | boolean | Diagonal-up border enabled |
| `border.diagonalDown` | boolean | Diagonal-down border enabled |
| `alignment.wrapText` | boolean | Text wrapping enabled |
| `alignment.horizontal` | string | Horizontal alignment |
| `halign` | string | Horizontal alignment (alias) |
| `alignment.vertical` / `valign` | string | Vertical alignment |
| `numFmtId` | number | Number format ID |
| `numberformat` | string | Number format string (built-in IDs resolved to format strings) |
| `merge` | string | Merge range if cell is part of a merged area |

## Row Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `height` | number | Row height |
| `hidden` | boolean | Whether the row is hidden |

## Column Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `width` | number | Column width |
| `hidden` | boolean | Whether the column is hidden |
| `customWidth` | boolean | Whether a custom width is set |

## Examples

```bash
# Get a single cell
officecli get data.xlsx /Sheet1/A1
```

```
/Sheet1/A1
  value: Revenue
  type: SharedString
  font.bold: true
  font.size: 12pt
  font.name: Calibri
  font.color: #333333
```

```bash
# Get a cell range
officecli get data.xlsx /Sheet1/A1:D10

# Get a row
officecli get data.xlsx /Sheet1/row[5]
```

```
/Sheet1/row[5]
  height: 20
  hidden: false
```

```bash
# Get a column
officecli get data.xlsx /Sheet1/col[A]

# Get as JSON
officecli get data.xlsx /Sheet1/A1 --json
```

## See Also

- [Cell](excel-cell) - Overview of cell operations
- [Cell set](excel-cell-set) - Modify cell properties
- [get - Excel](command-get-excel) - All Excel get paths

---
*Based on OfficeCLI v1.0.13*
