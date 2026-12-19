"""Write each tool page's first screen into its HTML, so nothing moves when app.js starts.

Every tool page holds every tool's settings, and app.js shows the right ones when it runs.
Until then the browser drew the default state (empty intro line, "Drop images here", all
settings panels), and the page jumped once the script switched it. Google counts that jump
(Cumulative Layout Shift) against the page. This script writes the same state app.js would set.

Run from the repo root after changing a tool page, the TOOLS list in assets/app.js, or assets/hi.js:
    python3 tools/prerender.py
tools/gen_hindi_tools.py, gen_size_pages.py and gen_exam_pages.py keep the result: the first copies
bake() for Hindi pages, the others copy pages that are already baked.
"""
import glob
import html
import json
import re
import subprocess


def tools():
    """accept and lede of each tool, read from the TOOLS list in assets/app.js"""
    src = open("assets/app.js", encoding="utf-8").read()
    out = {}
    for m in re.finditer(r'^\s+([a-z0-9]+):\{h1:"[^\n]*$', src, re.M):
        line = m.group(0)
        acc = re.search(r'accept:"(\w+)"', line)
        lede = re.search(r'lede:("(?:[^"\\]|\\.)*")', line)
        if acc and lede:
            out[m.group(1)] = {"accept": acc.group(1), "lede": json.loads(lede.group(1))}
    return out


def hindi():
    out = subprocess.run(["node", "-e", "global.window={};require('./assets/hi.js');console.log(JSON.stringify(window.SARAL_HI))"],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def set_hidden(tag, hide):
    tag = re.sub(r"\s+hidden(?=[\s>/])", "", tag)
    return tag[:-1] + " hidden>" if hide else tag


def bake(s, TOOLS, HI=None):
    m = re.search(r'window\.SARAL_PAGE=\{tool:"([a-z0-9]+)"', s)
    if not m or m.group(1) not in TOOLS:
        return s
    k = m.group(1)
    tool = TOOLS[k]
    t = (lambda x: HI.get(x, x)) if HI else (lambda x: x)
    acc = tool["accept"]
    # same rules as render() in assets/app.js, for a page with no files added yet
    s = re.sub(r'(<p class="lede" id="lede">).*?(</p>)', lambda m: m.group(1) + t(tool["lede"]) + m.group(2), s, count=1, flags=re.S)
    title = "Drop images or PDFs here" if acc == "any" else "Drop PDF files here" if acc == "pdf" else "Drop images here"
    s = re.sub(r'(<p class="big" id="drop-title">).*?(</p>)', lambda m: m.group(1) + html.escape(t(title), quote=False) + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'<p class="small img-only"[^>]*>', lambda m: set_hidden(m.group(0), acc == "pdf"), s)
    s = re.sub(r'<p class="small pdf-only"[^>]*>', lambda m: set_hidden(m.group(0), acc != "pdf"), s)
    s = re.sub(r'<button [^>]*id="try-example"[^>]*>', lambda m: set_hidden(m.group(0), acc == "pdf"), s, count=1)
    s = re.sub(r'<[a-z]+ [^>]*data-for="([^"]*)"[^>]*>', lambda m: set_hidden(m.group(0), k not in m.group(1).split()), s)
    s = re.sub(r'<[a-z]+ [^>]*data-tool-content="([^"]*)"[^>]*>', lambda m: set_hidden(m.group(0), m.group(1) != k), s)
    return s


if __name__ == "__main__":
    TOOLS, HI = tools(), hindi()
    n = 0
    for f in sorted(glob.glob("**/index.html", recursive=True)):
        s = open(f, encoding="utf-8").read()
        new = bake(s, TOOLS, HI if '<html lang="hi">' in s else None)
        if new != s:
            open(f, "w", encoding="utf-8").write(new)
            n += 1
    print(f"baked {n} pages")
