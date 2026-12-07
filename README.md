# Design Token Auditor (`design-token-auditor`)

A Python command-line utility that validates design tokens from a JSON file and compiles clean CSS custom properties (`variables.css`).

## What It Does
- **Hex Color Validation:** Flags malformed hex color codes (`[INVALID HEX]`) and excludes them from the CSS output so broken values do not reach production.
- **Duplicate Detection:** Normalizes hex casing and warns when multiple tokens share the exact same color value (`[DUPLICATE]`).
- **Documentation Checks:** Highlights color tokens that are missing a `description` field (`[MISSING DESC]`).
- **CSS Variable Export:** Generates a ready-to-use `variables.css` file containing valid `--color-*` and spacing custom properties under `:root`.

## How to Run

1. Run the auditor against your token JSON file:
   ```bash
   python3 Design_token_auditor.py token.json