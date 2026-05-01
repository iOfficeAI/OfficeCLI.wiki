# skills

Install OfficeCLI skill definitions into AI agent clients.

## Synopsis

```bash
officecli skills <subcommand> [args]
officecli skill <name>             # Facade: ensure installed + print SKILL.md to stdout
officecli skills <target>          # Legacy: install base skill to specific agent
```

> `skill` and `skills` are interchangeable — routing is by the second token, so the singular/plural typo is forgiven.

## Subcommands

| Subcommand | Description |
|------------|-------------|
| `list` | Show all available skills with install status |
| `install` | Install base SKILL.md to all detected agents |
| `install <skill>` | Install a specific specialized skill to all detected agents |
| `install <skill> <agent>` | Install a specific specialized skill to a single agent (e.g. `install pptx hermes`). Token order is auto-detected — `install hermes pptx` works the same. |
| `<target>` | Legacy: install base SKILL.md to a specific agent client |

## Skill facade (dynamic load)

`officecli skill <name>` is the agent-friendly entry point: it ensures the named skill is installed to all detected agents (idempotent — writes a summary to stderr) and prints the SKILL.md contents to stdout. Agents don't need to know per-agent on-disk paths or track install state.

```bash
officecli skill morph-ppt           # ensure installed + dump SKILL.md
officecli skill financial-model
```

## Specialized Skills

| Skill Name | Directory | Description |
|------------|-----------|-------------|
| `pptx` | `officecli-pptx` | PowerPoint document operations |
| `word` / `docx` | `officecli-docx` | Word document operations |
| `excel` / `xlsx` | `officecli-xlsx` | Excel spreadsheet operations |
| `morph-ppt` | `officecli-morph-ppt` | Morph-animated presentations |
| `pitch-deck` | `officecli-pitch-deck` | Investor/product pitch decks |
| `academic-paper` | `officecli-academic-paper` | Academic papers with TOC/equations |
| `data-dashboard` | `officecli-data-dashboard` | Data dashboards from tabular data |
| `financial-model` | `officecli-financial-model` | Formula-driven financial models (3-statement, DCF, cap table) |

## Supported Targets

| Target | Aliases | Install Location |
|--------|---------|-----------------|
| Claude Code | `claude`, `claude-code` | `~/.claude/skills/officecli/` |
| GitHub Copilot | `copilot`, `github-copilot` | `~/.copilot/skills/officecli/` |
| OpenAI Codex | `codex`, `openai-codex` | `~/.agents/skills/officecli/` |
| Cursor | `cursor` | `~/.cursor/skills/officecli/` |
| Windsurf | `windsurf` | `~/.windsurf/skills/officecli/` |
| MiniMax CLI | `minimax` | `~/.minimax/skills/officecli/` |
| OpenClaw | `openclaw` | `~/.openclaw/skills/officecli/` |
| NanoBot | `nanobot` | `~/.nanobot/workspace/skills/officecli/` |
| ZeroClaw | `zeroclaw` | `~/.zeroclaw/workspace/skills/officecli/` |
| OpenCode | `opencode` | `~/.opencode/skills/officecli/` |
| Hermes | `hermes` | `~/.hermes/skills/officecli/` |
| All clients | `all` | Auto-detects installed tools and installs to all |

## Examples

```bash
# List all available skills and install status
officecli skills list

# Install base skill to all detected agents
officecli skills install

# Install a specific specialized skill (all agents)
officecli skills install morph-ppt
officecli skills install financial-model
officecli skills install pitch-deck

# Install a specific skill into a single agent
officecli skills install pptx hermes
officecli skills install pptx claude

# Facade: ensure installed and print SKILL.md (good for agent harnesses)
officecli skill morph-ppt

# Install for a specific agent client (legacy)
officecli skills claude
officecli skills copilot
officecli skills codex

# Install for all supported clients (legacy)
officecli skills all
```

## Notes

- The installed `SKILL.md` contains a strategy guide and format-specific property reference for the agent to use when generating OfficeCLI commands.
- On first install, OfficeCLI automatically detects installed AI tools and installs skills. Subsequent upgrades skip auto-installation to preserve custom modifications.
- For AI protocol-level integration (MCP), see [mcp](command-mcp) instead.

## See Also

- [mcp](command-mcp) - Built-in MCP server for direct AI tool integration
- [Agent Guide](agent-guide) - Wiki navigation for AI agents

---
*Based on OfficeCLI v1.0.68*
