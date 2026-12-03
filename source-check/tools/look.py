# usage: python -I look.py <key> <word or phrase> [...]      every place the words stand, with the page
#        python -I look.py <key> --page N [M ...]              the whole text of the pages
#        python -I look.py <key> --all <word> <word>           only passages that hold all the words within 400 chars
# Reads pages/<key>.txt (built by sources.py). The search ignores case, line breaks and line-end hyphens.
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import LIG  # noqa: E402
key, args = sys.argv[1], sys.argv[2:]
path = os.path.join(ROOT, "pages", key + ".txt")
if not os.path.exists(path):
    print("no source text for", key)
    sys.exit(1)
t = io.open(path, encoding="utf-8").read()
parts = re.split(r"\n=== pdf page (\d+) ===\n", t)
pages = [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)] or [("txt", t)]
width = 260
if args and args[0] == "--width":
    width, args = int(args[1]), args[2:]
if args and args[0] == "--in":      # --in 5-9 : search only these pdf pages
    lo, hi = (args[1].split("-") + [args[1]])[:2]
    pages = [(p, b) for p, b in pages if p.isdigit() and int(lo) <= int(p) <= int(hi)]
    args = args[2:]
if args and args[0] == "--page":
    for n in args[1:]:
        for p, body in pages:
            if p == n:
                print("=== pdf page %s ===\n%s" % (p, body))
    sys.exit(0)
need_all = bool(args) and args[0] == "--all"
if need_all:
    args = args[1:]
hits = 0
for p, body in pages:
    for lig, plain in LIG.items():
        body = body.replace(lig, plain)
    flat = re.sub(r"\s+", " ", re.sub(r"(?<=[A-Za-z])-\s*\n\s*(?=[a-z])", "", body))
    low = flat.lower()
    spans = []
    if need_all:
        for m in re.finditer(re.escape(args[0].lower()), low):
            a, b = max(0, m.start() - 400), m.end() + 400
            if all(w.lower() in low[a:b] for w in args[1:]):
                spans.append((max(0, m.start() - width), m.end() + width))
    else:
        for w in args:
            for m in re.finditer(re.escape(w.lower()), low):
                spans.append((max(0, m.start() - width), m.end() + width))
    spans.sort()
    merged = []
    for a, b in spans:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    for a, b in merged:
        hits += 1
        print("--- p.%s: ...%s..." % (p, flat[a:b]))
print("(%d passages)" % hits)
