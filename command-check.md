# check (removed)

The standalone `officecli check` command was removed. Its functionality
is now part of [`view <file> issues`](command-view), which enumerates
all document problems in a single place — text overflow, missing alt
text, formula errors, structure issues, and more.

## Migration

| Before | After |
|--------|-------|
| `officecli check slides.pptx` | `officecli view slides.pptx issues` |
| `officecli check report.xlsx` | `officecli view report.xlsx issues` |
| `officecli check slides.pptx --json` | `officecli view slides.pptx issues --json` |

Filter to overflow only by combining with `--type format` (overflow
issues are emitted as `Format` / `Warning` with ID prefix `O`):

```bash
officecli view slides.pptx issues --type format
```

## Why the merge?

`check` and `view issues` were overlapping:

- `view issues` already produced a typed, filterable, paginated
  `List<DocumentIssue>` with severity + suggestion per issue
- `check` produced flat `(path, message)` tuples for text overflow only

Folding overflow detection into `view issues` gives one consistent
schema and one command to learn. The handler-level APIs
(`CheckShapeTextOverflow`, `CheckCellOverflow`, `CheckAllCellOverflow`)
are retained and still drive the inline overflow warning emitted when
`add`/`set` writes text to a potentially-overflowing container through
the resident server.

## See Also

- [view](command-view) — includes the `issues` output mode
- [validate](command-validate) — OpenXML schema validation (different)
- [Command Reference](command-reference)
