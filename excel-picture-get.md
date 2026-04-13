# Excel: Picture - get

Get picture properties.

**Path:** `/{SheetName}/picture[N]`

## Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `name` | string | Picture name |
| `alt` | string | Alternative text / description |
| `x` | string | X position (EMU or cm) |
| `y` | string | Y position |
| `width` | string | Width |
| `height` | string | Height |

## Examples

```bash
officecli get data.xlsx /Sheet1/picture[1]
officecli get data.xlsx /Sheet1/picture[1] --json
```

## See Also

- [Picture add](excel-picture-add) - Insert pictures
- [Picture set](excel-picture-set) - Modify pictures

---
*Based on OfficeCLI v1.0.45*
