import re
import sys

C_KEYWORDS = {
    "auto", "break", "case", "char", "const", "continue", "default", "do",
    "double", "else", "enum", "extern", "float", "for", "goto", "if",
    "inline", "int", "long", "register", "restrict", "return", "short",
    "signed", "sizeof", "static", "struct", "switch", "typedef", "union",
    "unsigned", "void", "volatile", "while", "_Bool", "_Complex", "_Imaginary"
}

def highlight_c_file(input_filename, output_filename):
    try:
        with open(input_filename, "r", encoding="utf-8") as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
        sys.exit(1)

    # Escape HTML special characters
    code = code.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    # Match exact C keywords using word boundaries
    pattern = r"\b(" + "|".join(C_KEYWORDS) + r")\b"
    highlighted_code = re.sub(pattern, r'<span class="keyword">\1</span>', code)

    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>{input_filename}</title>
    <style>
        body {{
            background-color: #1e1e1e;
            color: #d4d4d4;
            font-family: 'Courier New', Courier, monospace;
            padding: 20px;
        }}
        pre {{ margin: 0; }}
        .keyword {{
            color: #569cd6;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <pre><code>{highlighted_code}</code></pre>
</body>
</html>"""

    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Successfully generated: {output_filename}")

if __name__ == "__main__":
    # Check if correct number of arguments are provided
    if len(sys.argv) != 3:
        print("Usage: python highlight_c.py <input_file.c> <output_file.html>")
        sys.exit(1)

    # sys.argv[1] is input.c, sys.argv[2] is output.html
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    highlight_c_file(input_file, output_file)