# set

Modify properties of a document element.

## Synopsis

```
officecli set <file> <path> --prop <key=value> [--prop <key=value> ...]
```

## Description

Modifies one or more properties of the element at the specified path. Multiple properties can be set by repeating `--prop`. Reports which properties were applied and which were unsupported.

## Arguments

| Name | Type | Required | Default | Description |
|------|------|:--------:|---------|-------------|
| `file` | FileInfo | Yes | - | Office document path |
| `path` | string | Yes | - | DOM path to the element, or `selected` to apply to currently-selected elements in watch preview |

## Options

| Name | Type | Required | Default | Description |
|------|------|:--------:|---------|-------------|
| `--prop` | string (repeatable) | Yes | - | Property in `key=value` format |

## Format-Specific References

- [Word set](command-set-word) - All settable elements in `.docx`
- [Excel set](command-set-excel) - All settable elements in `.xlsx`
- [PowerPoint set](command-set-ppt) - All settable elements in `.pptx`

## Notes

- Property keys are **case-insensitive**.
- Boolean values: `true`/`1`/`yes` (truthy), `false`/`0`/`no`/empty (falsy).
- Color values: hex RGB without `#` prefix (e.g., `FF0000`).
- Dimensions: EMU or with unit suffix (`cm`, `in`, `pt`, `px`).
- **Query-selector paths (PPT/Excel):** You can use CSS-like selector paths in the `set` command to target elements by attribute, e.g., `officecli set slides.pptx "shape[name=Title]" --prop text="Hello"`.
- **Auto-create styles (Word):** Setting properties on a non-existent `/styles/{StyleId}` path automatically creates the style.
- **Selected pseudo-path:** When a `watch` process is running, `officecli set <file> selected --prop ...` applies the property set to each currently-selected element. Click or rubber-band in the browser preview to select.

## See Also

- [Command Reference](command-reference)
- [get](command-get) - Inspect element before modifying
- [add](command-add) - Add new elements

---
*Based on OfficeCLI v1.0.53*
