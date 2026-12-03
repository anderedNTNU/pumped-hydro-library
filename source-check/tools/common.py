# Shared by check.py and render.py: reading the ledger, the manifest, the verdict files and the page-marked texts.
import csv
import glob
import io
import os
import re

VERDICTS = {
    "OK": "the source says what the sentence says",
    "REWORD": "supported in substance, but a number, a term or the strength of the wording differs",
    "OVERREACH": "the source supports less than the sentence says",
    "WRONG": "the source says something else",
    "NOT-IN-SOURCE": "not found in the source after searching",
    "SECONDARY": "the source only passes it on from another source",
    "UNVERIFIABLE": "there is no file to read",
}
NEED_EVIDENCE = {"OK", "REWORD", "OVERREACH", "WRONG", "SECONDARY"}
FIELDS = ("key", "ev", "verdict", "page_note", "reason", "proposed", "searched", "confidence", "note", "checked")


def read_csv(path):
    return list(csv.DictReader(io.open(path, encoding="utf-8-sig")))


def read_verdicts(root):
    # verdicts/*.txt, blocks that start with "## <id>"; "field: value" lines; "ev:" may repeat;
    # a line that starts with two spaces continues the field above it
    out, problems = {}, []
    for path in sorted(glob.glob(os.path.join(root, "verdicts", "*.txt"))):
        cur = field = None
        for n, line in enumerate(io.open(path, encoding="utf-8").read().replace("\r\n", "\n").split("\n"), 1):
            where = "%s line %d" % (os.path.basename(path), n)
            if line.startswith("## "):
                cid = line[3:].strip()
                if cid in out:
                    problems.append("%s: id %s appears twice" % (where, cid))
                cur = out.setdefault(cid, {"ev": [], "_file": os.path.basename(path)})
                field = None
            elif cur is None or not line.strip() or line.startswith("#"):
                continue
            elif line.startswith("  ") and field:
                if field == "ev":
                    cur["ev"][-1] += " " + line.strip()
                else:
                    cur[field] += " " + line.strip()
            else:
                m = re.match(r"([a-z_]+):\s*(.*)$", line)
                if not m or m.group(1) not in FIELDS:
                    problems.append("%s: cannot read the line" % where)
                    continue
                field = m.group(1)
                if field == "ev":
                    cur["ev"].append(m.group(2).strip())
                else:
                    cur[field] = m.group(2).strip()
    for cid, v in out.items():
        ev = []
        for e in v["ev"]:
            parts = [p.strip() for p in e.split("|")]
            if len(parts) != 4:
                problems.append("%s: an ev line needs four parts (pdf page | printed page | anchor | what the source says)" % cid)
                continue
            ev.append({"page": parts[0], "printed": parts[1], "anchor": parts[2], "says": parts[3]})
        v["ev"] = ev
    return out, problems


LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "‘": "'", "’": "'",
       "“": '"', "”": '"', "–": "-", "—": "-", "‐": "-", "‑": "-", "−": "-",
       " ": " ", "­": ""}


def norm(t, join_hyphen):
    for a, b in LIG.items():
        t = t.replace(a, b)
    if join_hyphen == "keep":
        t = re.sub(r"(?<=[A-Za-z])-\s*\n\s*(?=[A-Za-z])", "-", t)
    elif join_hyphen:
        t = re.sub(r"(?<=[A-Za-z])-\s*\n\s*(?=[a-z])", "", t)
    return re.sub(r"\s+", " ", t).lower().strip()


def load_pages(root, key):
    # returns {page label: text}; the label is the pdf page number as a string, or "txt" for a text copy
    path = os.path.join(root, "pages", key + ".txt")
    if not os.path.exists(path):
        return None
    t = io.open(path, encoding="utf-8").read()
    if "=== text copy without page breaks ===" in t[:60]:
        return {"txt": t}
    parts = re.split(r"\n=== pdf page (\d+) ===\n", t)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def anchor_on_page(pages, page, anchor):
    text = pages.get(page)
    if text is None:
        return False
    return any(norm(anchor, False) in norm(text, j) for j in (True, "keep", False))


def copied_run(pages, page, says, limit=8):
    # the longest run of consecutive words of the paraphrase that stands word for word on the page
    text = norm(pages.get(page, ""), True)
    words = norm(says, True).split()
    best = 0
    for i in range(len(words)):
        j = i + limit + 1
        if j <= len(words) and " ".join(words[i:j]) in text:
            best = max(best, limit + 1)
    return best
