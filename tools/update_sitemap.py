"""Set every <lastmod> in sitemap.xml to the date its page last changed.

Run from the repo root before committing page changes:
    python3 tools/update_sitemap.py
A page with uncommitted changes gets today's date; otherwise the date of its last commit.
Accurate dates tell Google which pages are worth crawling again.
"""
import datetime
import re
import subprocess

SITE = "https://saralpdf.in"


def changed_on(path):
    if subprocess.run(["git", "status", "--porcelain", "--", path], capture_output=True, text=True).stdout.strip():
        return datetime.date.today().isoformat()
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


def main():
    xml = open("sitemap.xml", encoding="utf-8").read()

    def fix(m):
        url = m.group(1)
        path = url[len(SITE) + 1:] + "index.html"
        return f"<loc>{url}</loc>{m.group(2)}<lastmod>{changed_on(path)}</lastmod>"

    new = re.sub(r"<loc>([^<]+)</loc>(\s*)<lastmod>[0-9-]+</lastmod>", fix, xml)
    open("sitemap.xml", "w", encoding="utf-8").write(new)
    print(f"updated {len(re.findall('<lastmod>', new))} dates")


if __name__ == "__main__":
    main()
