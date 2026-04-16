# Word: Equation - add

Add a mathematical equation using LaTeX-like syntax, displayed as block or inline.

**Parent:** `/body` (display) or `/body/p[N]` (inline)

## Properties

| Property | Default | Description |
|----------|---------|-------------|
| `formula` | **(required)** | LaTeX-like formula |
| `mode` | `display` | `display` or `inline` |

## Supported LaTeX Commands

**Basic:** `\frac`, `\sqrt`, `\sum`, `\prod`, `\int`, `\lim`, superscript `^`, subscript `_`, `\text{}`, `\mathbf`, `\mathit`

**Environments:** `\begin{matrix}`, `\begin{pmatrix}`, `\begin{bmatrix}`, `\begin{cases}`, `\begin{align}`, `\begin{aligned}`, `\begin{gathered}`, `\begin{split}`, `\begin{eqnarray}`, `\begin{array}`

**Decorations:** `\boxed{}`, `\underbrace{}_{}`, `\overbrace{}^{}`, `\cancel{}`, `\bcancel{}`, `\xcancel{}`, `\color{name}{}`, `\textcolor{}{}`

**Operators:** `\arcsin`, `\arccos`, `\arctan`, `\arccot`, `\arcsec`, `\arccsc`, `\operatorname{}`, `\pmod{}`, `\bmod`

**Delimiters:** `\left(`, `\right)`, `\left[`, `\right]`, `\left\{`, `\right\}`, `\langle`/`\rangle`, `\lceil`/`\rceil`, `\lfloor`/`\rfloor`, `\lvert`/`\rvert`, `\lVert`/`\rVert`

**Symbols:** `\alpha`-`\omega`, `\infty`, `\partial`, `\nabla`, `\emptyset`, `\setminus`, `\complement`, `\cap`, `\cup`, `\,`, `\;`, `\!` (spacing)

## Examples

```bash
# Display equation
officecli add report.docx /body --type equation --prop "formula=E = mc^2"

# Inline equation in a paragraph
officecli add report.docx /body/p[1] --type equation --prop "formula=\\frac{a}{b}" --prop mode=inline

# Boxed equation
officecli add report.docx /body --type equation --prop "formula=\\boxed{x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}}"

# Aligned multi-line equations
officecli add report.docx /body --type equation --prop "formula=\\begin{align} x &= 2 \\\\ y &= 3 \\end{align}"

# Colored equation
officecli add report.docx /body --type equation --prop "formula=\\color{red}{E} = \\color{blue}{mc^2}"
```

---
*Based on OfficeCLI v1.0.49*
