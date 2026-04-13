# Excel: Named Range - set

Modify an existing named range.

**Path:** `/namedrange[N]` or `/namedrange[Name]`

## Properties

| Property | Accepted Values | Description |
|----------|----------------|-------------|
| `ref` | cell/range reference | Update the referenced range |
| `name` | text | Rename the range |
| `scope` | sheet name or `workbook` | Set the scope of the named range |
| `comment` | string | Update description |

## Examples

```bash
officecli set data.xlsx /namedrange[TaxRate] --prop ref="Sheet1!B2"
officecli set data.xlsx /namedrange[SalesRange] --prop comment="Updated sales data range"
```

---
*Based on OfficeCLI v1.0.44*
