# usage: python -I check.py [<source-check dir>]
# Checks every verdict in verdicts/*.txt against the ledger and against the page-marked source texts:
#   the id exists and the key is the key of that citation; the verdict is one of the allowed words;
#   a verdict that rests on the source has at least one evidence line, and its anchor (at most 8 words, word for
#   word from the source) stands on the page it names; the paraphrase is not copied from the page;
#   NOT-IN-SOURCE names what was searched for; every verdict says who checked it and when.
# Prints "no problems" when everything holds, and how many citations have a verdict.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ledger = {r["id"]: r for r in c.read_csv(os.path.join(ROOT, "ledger.csv"))}
verdicts, problems = c.read_verdicts(ROOT)
cache = {}
for cid, v in verdicts.items():
    row = ledger.get(cid)
    if not row:
        problems.append("%s: no such id in the ledger" % cid)
        continue
    if v.get("key") != row["key"]:
        problems.append("%s: key %r, but the ledger has %r" % (cid, v.get("key"), row["key"]))
    verdict = v.get("verdict", "")
    if verdict not in c.VERDICTS:
        problems.append("%s: verdict %r is not one of %s" % (cid, verdict, ", ".join(c.VERDICTS)))
        continue
    if not v.get("checked"):
        problems.append("%s: no 'checked' line (who and when)" % cid)
    if not v.get("reason") and verdict != "OK":
        problems.append("%s: verdict %s without a reason" % (cid, verdict))
    if verdict == "NOT-IN-SOURCE" and not v.get("searched"):
        problems.append("%s: NOT-IN-SOURCE without a 'searched' line" % cid)
    if row["pages_cited"] and verdict in c.NEED_EVIDENCE and not v.get("page_note"):
        problems.append("%s: the citation names %s, but there is no 'page_note' line" % (cid, row["pages_cited"]))
    if verdict in c.NEED_EVIDENCE:
        if not v["ev"]:
            problems.append("%s: verdict %s without an evidence line" % (cid, verdict))
        key = row["key"]
        if key not in cache:
            cache[key] = c.load_pages(ROOT, key)
        pages = cache[key]
        if pages is None:
            problems.append("%s: no source text for %s (run sources.py)" % (cid, key))
            continue
        for e in v["ev"]:
            n = len(e["anchor"].split())
            if not 1 <= n <= 8:
                problems.append("%s: anchor of %d words (1 to 8 allowed): %r" % (cid, n, e["anchor"]))
            if e["page"] not in pages:
                problems.append("%s: page %r is not in the source text of %s (has %s)"
                                % (cid, e["page"], key, "txt" if "txt" in pages else "1-%d" % len(pages)))
            elif not c.anchor_on_page(pages, e["page"], e["anchor"]):
                problems.append("%s: anchor not found on page %s of %s: %r" % (cid, e["page"], key, e["anchor"]))
            elif c.copied_run(pages, e["page"], e["says"]):
                problems.append("%s: the paraphrase holds more than 8 words in a row from page %s; rewrite it" % (cid, e["page"]))
            if not e["says"]:
                problems.append("%s: evidence line without a paraphrase" % cid)

chapters = sorted(set(r["chapter"] for r in ledger.values()), key=int)
print("%-9s %9s %8s   %s" % ("chapter", "citations", "checked", "verdicts"))
for ch in chapters:
    ids = [i for i, r in ledger.items() if r["chapter"] == ch]
    done = [verdicts[i].get("verdict", "?") for i in ids if i in verdicts]
    tally = ", ".join("%s %d" % (k, done.count(k)) for k in c.VERDICTS if done.count(k))
    print("%-9s %9d %8d   %s" % (ch, len(ids), len(done), tally))
print("%-9s %9d %8d" % ("total", len(ledger), len([i for i in ledger if i in verdicts])))
if problems:
    print("\nPROBLEMS (%d):" % len(problems))
    for p in problems:
        print("  " + p)
    sys.exit(1)
print("\nno problems")
