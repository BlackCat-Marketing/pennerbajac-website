"""Makes a preview copy of public/ with relative links (works on GitHub Pages and other subfolder hosts).
Run after build.py:  python3 tools/preview.py OUT_DIR"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "public"
OUT = pathlib.Path(sys.argv[1]).resolve()

if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)


def rel(match, prefix):
    attr, path = match.group(1), match.group(2)
    if path.startswith("#"):
        path = "index.html" + path
    elif path == "" or path.endswith("/"):
        path = path + "index.html"
    elif "#" in path and path.split("#")[0] == "":
        path = "index.html" + path
    return f'{attr}="{prefix}{path}"'


for f in OUT.rglob("*.html"):
    depth = len(f.relative_to(OUT).parts) - 1
    prefix = "../" * depth if depth else "./"
    html = f.read_text()
    html = re.sub(r'(href|src)="/(?!/)([^"]*)"', lambda m: rel(m, prefix), html)
    html = html.replace('<meta name="theme-color"', '<meta name="robots" content="noindex, nofollow">\n<meta name="theme-color"', 1)
    f.write_text(html)

css = OUT / "assets/css/site.css"
css.write_text(css.read_text().replace("url(/assets/fonts/", "url(../fonts/"))
(OUT / ".nojekyll").write_text("")
for name in ["_headers"]:
    (OUT / name).unlink(missing_ok=True)
print("preview written to", OUT)
