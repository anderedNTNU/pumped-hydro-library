# usage: python -I sources.py [<source-check dir>]
# Reads ledger.csv and frozen/references.bib and writes manifest.csv: one row per cited source with its
# bibliographic data, a link (DOI or URL), where it lies in the library, and what can be read (pdf / text only /
# note only / missing). For every source with a file it writes pages/<key>.txt, the text with a marker line
# "=== pdf page N ===" before every page (from the PDF with pdftotext, else from the text copy). The pages folder
# is ignored by git; it is rebuilt by running this script.
import csv
import io
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.dirname(ROOT)
PAGES = os.path.join(ROOT, "pages")
os.makedirs(PAGES, exist_ok=True)


def parse_bib(text):
    entries = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        typ, key = m.group(1).lower(), m.group(2)
        if typ in ("comment", "string", "preamble"):
            continue
        i, depth, j = m.end(), 1, m.end()
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        body, fields, p = text[i:j - 1], {}, 0
        for fm in re.finditer(r"(?:^|,|\n)\s*([A-Za-z_]+)\s*=\s*", body):
            if fm.start() < p:
                continue
            k, q = fm.group(1).lower(), fm.end()
            if q < len(body) and body[q] == "{":
                d, e = 0, q
                while e < len(body):
                    d += {"{": 1, "}": -1}.get(body[e], 0)
                    e += 1
                    if d == 0:
                        break
                val = body[q + 1:e - 1]
            elif q < len(body) and body[q] == '"':
                e = body.find('"', q + 1) + 1
                val = body[q + 1:e - 1]
            else:
                e = q
                while e < len(body) and body[e] not in ",\n":
                    e += 1
                val = body[q:e]
            fields[k] = re.sub(r"\s+", " ", val.replace("{", "").replace("}", "")).strip()
            p = e
        entries[key] = (typ, fields)
    return entries


def short_authors(a):
    if not a:
        return ""
    names = [x.strip() for x in a.split(" and ")]
    last = [n.split(",")[0].strip() if "," in n else n.split()[-1] for n in names]
    return last[0] if len(last) == 1 else (last[0] + " and " + last[1] if len(last) == 2 else last[0] + " et al.")


bib = parse_bib(io.open(os.path.join(ROOT, "frozen", "references.bib"), encoding="utf-8").read())
ledger = list(csv.DictReader(io.open(os.path.join(ROOT, "ledger.csv"), encoding="utf-8-sig")))
keys = sorted(set(r["key"] for r in ledger))
pdftotext = shutil.which("pdftotext")
refetched = []


def one_page(path, n):
    r = subprocess.run([pdftotext, "-enc", "UTF-8", "-f", str(n), "-l", str(n), path, "-"], capture_output=True)
    return r.stdout.decode("utf-8", errors="replace")


def page_count(path):
    if not one_page(path, 1):
        return 0
    lo, hi = 1, 2
    while hi <= 100000 and one_page(path, hi):
        lo, hi = hi, hi * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if one_page(path, mid):
            lo = mid
        else:
            hi = mid
    return lo

rows = []
for key in keys:
    typ, f = bib.get(key, ("NOT IN BIB", {}))
    folder = next((os.path.join(LIB, "literature", s, key) for s in ("papers", "grey-literature")
                   if os.path.isdir(os.path.join(LIB, "literature", s, key))), "")
    pdf = txt = ""
    if folder:
        names = sorted(os.listdir(folder))
        pdf = next((n for n in ("paper.pdf", "source.pdf") if n in names), "") or next((n for n in names if n.lower().endswith(".pdf")), "")
        txt = next((n for n in ("paper.txt", "source.txt") if n in names), "")
    status = "pdf" if pdf else "text only" if txt else "note only" if folder else "missing"
    n_pages, out = "", os.path.join(PAGES, key + ".txt")
    if pdf and pdftotext:
        path = os.path.join(folder, pdf)
        r = subprocess.run([pdftotext, "-enc", "UTF-8", path, "-"], capture_output=True)
        pages = r.stdout.decode("utf-8", errors="replace").split("\f")
        if pages and not pages[-1].strip():
            pages = pages[:-1]
        # Some PDFs hold form-feed characters inside a page (from symbol fonts), which would shift every later
        # page number. Count the real pages (pdftotext prints nothing for a page past the end) and, when the
        # counts differ, extract page by page instead.
        real = page_count(path)
        if real and real != len(pages):
            pages = [one_page(path, i).replace("\f", " ") for i in range(1, real + 1)]
            refetched.append(key)
        n_pages = len(pages)
        io.open(out, "w", encoding="utf-8", newline="\n").write(
            "".join("\n=== pdf page %d ===\n%s" % (i, p) for i, p in enumerate(pages, 1)))
    elif txt:
        t = io.open(os.path.join(folder, txt), encoding="utf-8", errors="replace").read()
        pages = t.split("\f") if "\f" in t else [t]
        if pages and not pages[-1].strip():
            pages = pages[:-1]
        n_pages = len(pages) if len(pages) > 1 else ""
        io.open(out, "w", encoding="utf-8", newline="\n").write(
            "".join("\n=== pdf page %d ===\n%s" % (i, p) for i, p in enumerate(pages, 1)) if len(pages) > 1
            else "\n=== text copy without page breaks ===\n" + t)
    doi = f.get("doi", "")
    link = ("https://doi.org/" + doi) if doi else f.get("url", "")
    mine = [r for r in ledger if r["key"] == key]
    rows.append({
        "key": key, "status": status, "citations": len(mine),
        "chapters": " ".join(sorted(set(r["chapter"] for r in mine))),
        "type": typ, "authors": short_authors(f.get("author", "")) or f.get("institution", "") or f.get("organization", ""),
        "year": f.get("year", "") or f.get("date", "")[:4], "title": f.get("title", ""),
        "container": f.get("journaltitle", "") or f.get("journal", "") or f.get("booktitle", "") or f.get("publisher", ""),
        "link": link,
        "library_file": (os.path.relpath(os.path.join(folder, pdf or txt), LIB).replace("\\", "/") if (pdf or txt) else
                         (os.path.relpath(folder, LIB).replace("\\", "/") if folder else "")),
        "pdf_pages": n_pages,
    })
cols = ["key", "status", "citations", "chapters", "type", "authors", "year", "title", "container", "link",
        "library_file", "pdf_pages"]
with io.open(os.path.join(ROOT, "manifest.csv"), "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)

by = {}
for r in rows:
    by.setdefault(r["status"], []).append(r)
if refetched:
    print("extracted page by page (form feeds inside pages): " + ", ".join(refetched))
print("sources: %d | " % len(rows) + " | ".join("%s: %d (%d citations)" % (s, len(v), sum(x["citations"] for x in v))
                                                 for s, v in sorted(by.items())))
print("pdftotext:", pdftotext or "NOT FOUND")
for s in ("missing", "note only", "text only"):
    print("\n" + s.upper())
    for r in by.get(s, []):
        print("  %-42s %2d cit. ch. %-7s %s (%s) | %s" % (r["key"], r["citations"], r["chapters"], r["authors"][:28],
                                                          r["year"], r["link"] or "NO LINK IN BIB"))
nobib = [r["key"] for r in rows if r["type"] == "NOT IN BIB"]
if nobib:
    print("\nKEYS NOT IN references.bib:", ", ".join(nobib))
