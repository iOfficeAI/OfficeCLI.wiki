# Word: SDT / Content Control

Structured Document Tags (content controls) for forms and structured content.

**Path:** `/body/sdt[N]`

## Operations

- [add](word-sdt-add) - Add content controls

## get

Returns: `alias`, `tag`, `lock`, `id`, `sdtType`, `items`, `text`, `childCount`

```bash
officecli get report.docx /body/sdt[1]
```

## set

| Property | Description |
|----------|-------------|
| `alias`/`name` | Display name |
| `tag` | Tag identifier |
| `lock` | Lock mode |
| `text` | Content text |

```bash
officecli set report.docx /body/sdt[1] --prop alias="Full Name" --prop tag="name_field"
officecli set report.docx /body/sdt[1] --prop text="Default value"
```

## query

Not yet supported.

## remove

```bash
officecli remove report.docx /body/sdt[1]
```

---
*Based on OfficeCli v1.0.7*
