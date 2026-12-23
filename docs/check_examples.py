"""Compare the tables and Python blocks of the docs with the source files.

Reads the sources as text and AST. Never imports the package.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = "ovos_ocp_rss_plugin"
CLASS = "OCPRSSFeedExtractor"
INHERITED = {"validate_uri"}
errors = []


def check(label, found, expected):
    print(f"{label}: {sorted(found)}")
    if found != expected:
        errors.append(f"{label}: docs {sorted(found)} != source {sorted(expected)}")


def table(page, header):
    """Rows of the table whose first header cell is `header`, without code marks."""
    lines = (ROOT / page).read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(f"| {header} |"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip().strip("`") for cell in line.strip("|").split("|")])
    return rows


tree = ast.parse((ROOT / PACKAGE / "__init__.py").read_text())
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == CLASS)
methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
seis = ast.literal_eval(next(n for n in ast.walk(methods["supported_seis"])
                             if isinstance(n, ast.Return)).value)
result = next(n.value for n in ast.walk(methods["get_rss_first_stream"])
              if isinstance(n, ast.Return) and isinstance(n.value, ast.Dict) and n.value.keys)
keys = {k.value for k in result.keys}
project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]

check("result keys", {row[0] for row in table("docs/feeds.md", "Key")}, keys)

members = {row[0]: row[1] for row in table("docs/python.md", "Member")}
check("class members", set(members), set(methods) - {"__init__"} | INHERITED)
check("supported_seis", set(re.findall(r'"(\w+)"', members.get("supported_seis", ""))), set(seis))

check("entry points",
      {tuple(row) for row in table("docs/python.md", "Group")},
      {(group, name, target)
       for group, items in project["entry-points"].items()
       for name, target in items.items()})

for page in ["README.md", *sorted(str(p.relative_to(ROOT)) for p in (ROOT / "docs").glob("*.md"))]:
    text = (ROOT / page).read_text()
    for prefix in re.findall(r"\b(\w+)//(?:https?:|<)", text):
        if prefix not in seis:
            errors.append(f"{page}: unknown URI prefix {prefix}//")
    for name in re.findall(r"uv pip install (?:--prerelease=allow )?([\w-]+)", text):
        if name.replace("-", "_") != project["name"].replace("-", "_"):
            errors.append(f"{page}: unknown package {name}")
    for number, block in enumerate(re.findall(r"^```python\n(.*?)^```", text, re.S | re.M), 1):
        code = ast.parse(block)
        for node in ast.walk(code):
            if isinstance(node, ast.ImportFrom) and node.module == PACKAGE:
                errors += [f"{page}: {PACKAGE} has no {a.name}" for a in node.names if a.name != CLASS]
        instances = {t.id for n in ast.walk(code)
                     if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call)
                     and getattr(n.value.func, "id", "") == CLASS
                     for t in n.targets}
        for node in ast.walk(code):
            if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)
                    and node.value.id in instances | {CLASS}
                    and node.attr not in set(methods) | INHERITED):
                errors.append(f"{page}: {CLASS} has no {node.attr}")
        print(f"{page}: python block {number} parsed")

for error in errors:
    print(f"FAIL {error}")
sys.exit(1 if errors else 0)
