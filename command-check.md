# check

Scan a document for layout issues — primarily text overflow where visible text would be clipped by the container.

## Synopsis

```bash
officecli check <file>
officecli check <file> --json
```

## Supported formats

- **PowerPoint (`.pptx`)** — scans each shape's text body against its frame; flags text that overflows the shape.
- **Excel (`.xlsx`)** — scans cells with `wrapText=true` where wrapped content cannot fit the visible row-height budget.

Other formats return an error.

## Excel overflow rules

Excel check is deliberately narrow to avoid false positives:

- **Merged cells with `wrapText`** — always checked (Excel cannot auto-fit merged rows).
- **Non-merged cells** — only checked when the row has an explicit `customHeight`.
- **Overflow-right on non-`wrapText` cells** — ignored (normal Excel rendering behavior).
- **30%-of-a-line tolerance** — filters line-height metric noise.

Suggestions include a specific `rowHeight` (pt) for merged cells and `clear customHeight` for non-merged rows.

## Inline warnings on add/set

Excel and PowerPoint emit the same overflow warning inline when running `add` or `set` commands that write text to a potentially-overflowing container. Warnings fire in direct-handler mode only (not through the resident server).

## Output

Default text output:

```
Checking layout: slides.pptx
  /slide[3]/shape[2]: Text overflows shape bounds (needs ~35pt more height)
  /slide[5]/shape[4]: Text overflows shape bounds (needs ~12pt more height)
Found 2 layout issue(s).
```

With `--json`, returns an envelope with `issues` array, each entry having `path` and `issue` fields.

## Exit codes

- `0` — no issues found
- `2` — one or more issues found
- `1` — runtime error

## Examples

```bash
# Scan a deck
officecli check slides.pptx

# Scan an Excel workbook
officecli check report.xlsx

# JSON output for tooling
officecli check slides.pptx --json
```

## See Also

- [validate](command-validate) — OpenXML schema validation (different from layout check)
- [Command Reference](command-reference) — All commands

---
*Based on OfficeCLI v1.0.53*
