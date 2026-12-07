import json
import re
import sys
from pathlib import Path

# Step 2: Rule for valid 3-digit or 6-digit hex colors (e.g., #FFF or #2563EB)
HEX_PATTERN = re.compile(r"^#([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})$")

def audit_and_export(input_path: Path, output_path: Path) -> None:
    # Step 3a: Make sure the input JSON file actually exists
    if not input_path.exists():
        print(f"Error: File not found -> {input_path}")
        sys.exit(1)

    # Step 3b: Read JSON text and convert into Python dictionaries
    data = json.loads(input_path.read_text(encoding="utf-8"))
    colors = data.get("colors", {})
    spacing = data.get("spacing", {})

    warnings = []
    seen_hex = {}
    css_lines = [":root {"]

    # Step 4: Audit each color token and collect valid ones for CSS
    for name, token in colors.items():
        value = token.get("value", "").strip()
        desc = token.get("description", "").strip()

        #Check 1: Is the hex format valid?
        if not HEX_PATTERN.match(value):
            warnings.append(f"[INVALID HEX] '{name}' has invalid color value '{value}' (skipped)")
            continue

        #Normalize casing so #abc and #ABC are treated identically
        normalized = value.upper()

        #Check 2: Is this hex value already used by another token?
        if normalized in seen_hex:
            warnings.append(f"[DUPLICATE] '{name}' ({normalized}) duplicates '{seen_hex[normalized]}'")
        else:
            seen_hex[normalized] = name

        #Check 3: Does the token have a description?
        if not desc:
            warnings.append(f"[MISSING DESC] '{name}' has no description")

        # Add valid color token as a CSS custom property
        css_lines.append(f" --color--{name}: {normalized};")

    #Step 5: Convert spacing tokens into CSS custom properties
    for name, token in spacing.items():
        value = token.get("value", "").strip()
        if value:
            css_lines.append(f" --{name}: {value};")

    #Step 6a: Close :root and write variables.css
    css_lines.append("}")
    output_path.write_text("\n".join(css_lines) + "\n", encoding = "utf-8")

    #Step 6b: Print the audit summary in the terminal 
    print("===DESIGN TOKEN AUDIT REPORT ===")
    if warnings:
        for w in warnings:
            print(f" * {w}")
        else:
            print (" * All tokens passed with zero warnings!")

            print (f"\nExported clean CSS variables to: {output_path}")

if __name__ == "__main__":
    #Read the file path passed when running the script from terminal
    if len(sys.argv) <2:
        print("Usage: python 3 auditor.py <path-to-token.json> [output.css]")
        sys.exit(1)

    tokens_file = Path(sys.argv[1])
    css_file = (
        Path(sys.argv[2])
        if len(sys.argv) >2
        else tokens_file.with_name("variables.css")

    )
audit_and_export(tokens_file, css_file)
    