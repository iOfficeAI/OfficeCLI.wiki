# Excel: Pivot Table

Pivot table operations.

**Path:** `/{SheetName}/pivottable[N]`

## Operations

- [add](excel-pivottable-add) - Create pivot tables
- [get](excel-pivottable-get) - Returned attributes

## set

| Property | Accepted Values | Description |
|----------|----------------|-------------|
| `name` | text | Pivot table name |
| `style` | style name | Style (e.g., `PivotStyleLight16`, `PivotStyleMedium9`) |
| `rows` | comma list of header names or column indices | Replace the row-axis fields |
| `cols` (alias `columns`) | comma list of header names or column indices | Replace the column-axis fields |
| `values` | comma list of `Field[:func[:showAs]]` | Replace the value (data) fields. Default `func` is `sum`. Accepts the `Get` readback shape `Sum of Field:sum:N` for round-trip. |
| `filters` | comma list of header names or column indices | Replace the page (filter) fields |
| `aggregate` | comma list, positional with `values` | Override per-value-field aggregate function (`sum`, `count`, `average`, `max`, `min`, `product`, `countNums`, `stdDev`, `stdDevp`, `var`, `varp`) without restating `values=` |
| `showDataAs` (alias `showdataas`) | comma list, positional with `values` | Override per-value-field display calculation (`normal`, `percent_of_total`, `percent_of_row`, `percent_of_col`, `running_total`, `difference`, `percent_diff`, `index`) |
| `sort` | `asc` \| `desc` \| `none` | Sort row/column labels by the first value field |
| `grandTotals` (aliases `rowGrandTotals`, `colGrandTotals` / `columnGrandTotals`) | `true` \| `false` | Show or hide grand-total rows/columns |

Setting any of `rows`, `cols`, `values`, or `filters` rebuilds the affected
field areas in place. A field cannot live in two axes at once: when one
axis claims a field, the field is dropped from the other axes in the same
`set` call.

```bash
officecli set data.xlsx /Sheet1/pivottable[1] --prop style=PivotStyleMedium9
officecli set data.xlsx /Sheet1/pivottable[1] --prop rows=Region --prop values=Sales:sum
officecli set data.xlsx /Sheet1/pivottable[1] --prop aggregate=average
officecli set data.xlsx /Sheet1/pivottable[1] --prop sort=desc
officecli set data.xlsx /Sheet1/pivottable[1] --prop grandTotals=false
```

## query

Selector: `pivottable`, `pivot`. Supports `:contains()` on name.

```bash
officecli query data.xlsx "pivottable"
officecli query data.xlsx 'pivot:contains("Sales")'
```

## remove

```bash
officecli remove data.xlsx /Sheet1/pivottable[1]
```

---
*Based on OfficeCLI v1.0.38*
