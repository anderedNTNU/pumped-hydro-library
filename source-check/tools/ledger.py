# usage: python -I ledger.py [<source-check dir>]
# Reads the frozen chapter files and writes ledger.csv: one row per cited key per citation command.
# Each row holds a fixed id (chapter-number), where the citation stands, the key, the page note, and the unit of
# text the citation backs: the sentence (or the table row) that holds it, plus the uncited sentences right before
# and right after it in the same paragraph as context. Comment lines and comment blocks are left out.
import csv
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FROZEN = os.path.join(ROOT, "frozen")
FILES = ["01_introduction_version_2.tex", "02_background_version_3.tex", "03_theory.tex",
         "04_literature_review_new.tex", "05_Problem_Description.tex", "06_mathematical_model.tex"]
SKIP = "\x01"   # stands for a line that held only a comment (no paragraph break in TeX)
CUT = "\x02"    # hard boundary between units (heading, item, float)


def strip_pct(line):
    m = re.search(r"(?<!\\)%", line)
    return (line[:m.start()], line[m.start() + 1:].strip()) if m else (line, "")


def mask(text):
    out, comments, inside = [], {}, False
    for n, line in enumerate(text.split("\n"), 1):
        code, com = strip_pct(line)
        if not inside and "\\begin{comment}" in code:
            inside = True
        if inside:
            if "\\end{comment}" in line:
                inside = False
            out.append(SKIP)
            continue
        if com:
            comments[n] = com
        out.append(SKIP if (code.strip() == "" and line.strip() != "") else code)
    return "\n".join(out), comments


def match_brace(s, i):
    # s[i] == "{"; returns the index just after the matching "}"
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{" and (j == 0 or s[j - 1] != "\\"):
            depth += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(s)


CITE_START = re.compile(r"\\([A-Za-z]*cite[A-Za-z]*)\*?")


def parse_cites(s):
    # yields (start, end, command, [(key, prenote, postnote), ...])
    res, pos = [], 0
    while True:
        m = CITE_START.search(s, pos)
        if not m:
            return res
        cmd, i, groups = m.group(1), m.end(), []
        multi = cmd.endswith("s")
        while True:
            j, opts = i, []
            while True:
                k = j
                while k < len(s) and s[k] in " \t\n":
                    k += 1
                if k < len(s) and s[k] == "[" and len(opts) < 2:
                    e = s.find("]", k)
                    if e < 0:
                        break
                    opts.append(s[k + 1:e])
                    j = e + 1
                else:
                    break
            k = j
            while k < len(s) and s[k] in " \t\n":
                k += 1
            if k < len(s) and s[k] == "{" and (opts or not groups or k == i):
                e = s.find("}", k)
                keys = [x.strip() for x in s[k + 1:e].split(",") if x.strip()]
                pre, post = ("", "")
                if len(opts) == 1:
                    post = opts[0]
                elif len(opts) == 2:
                    pre, post = opts
                groups.append((keys, pre, post))
                i = e + 1
                if not multi:
                    break
            else:
                break
        if groups:
            flat = [(k, pre, post) for keys, pre, post in groups for k in keys]
            res.append((m.start(), i, cmd, flat))
            pos = i
        else:
            pos = m.end()


WRAP = re.compile(r"\\(?:textbf|emph|textit|texttt|textsc|underline|mbox|text|paragraph|subsubsection|subsection|section|caption|acrshort|acrlong|acrfull|gls|Gls|glspl)\*?\{([^{}]*)\}")
DISPLAY = re.compile(r"\\begin\{(equation|align|subequations|gather|multline|eqnarray)\*?\}.*?\\end\{\1\*?\}|\\\[.*?\\\]", re.S)


def note(text):
    return text.replace("~", " ").replace("--", "–").strip()


def clean(tex, table=False):
    t = tex.replace(SKIP, " ").replace(CUT, " ")
    out, pos = [], 0
    for a, b, cmd, flat in parse_cites(t):
        out.append(t[pos:a])
        out.append("[" + "; ".join(k + ((", " + note(po)) if po else "") for k, pr, po in flat) + "]")
        pos = b
    out.append(t[pos:])
    t = "".join(out)
    t = DISPLAY.sub(" [equation] ", t)
    t = re.sub(r"\\label\{[^{}]*\}", "", t)
    t = re.sub(r"\\(?:ref|eqref|autoref|cref|Cref|pageref)\{[^{}]*\}", "[ref]", t)
    t = re.sub(r"\\footnote\{", " (footnote: ", t)
    for _ in range(6):
        new = WRAP.sub(r"\1", t)
        if new == t:
            break
        t = new
    t = re.sub(r"\\(?:begin|end)\{[A-Za-z*]+\}(?:\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\(?:centering|noindent|par|item|hline|toprule|midrule|bottomrule|endhead|endfirsthead|endfoot|endlastfoot|newline|medskip|smallskip|bigskip|nopagebreak|clearpage|newpage|raggedright|arraybackslash)\b", " ", t)
    t = re.sub(r"\\(?:vspace|hspace|includegraphics|addlinespace|multicolumn|cmidrule)\*?(?:\[[^\]]*\])?(?:\([^)]*\))?(?:\{[^{}]*\})*", " ", t)
    if table:
        t = t.replace("\\\\", " ").replace("&", " | ")
    t = t.replace("\\%", "%").replace("\\&", "&").replace("\\_", "_").replace("\\,", " ").replace("\\;", " ")
    t = t.replace("\\ ", " ").replace("~", " ").replace("---", "—").replace("--", "–")
    t = t.replace("``", "\u201c").replace("''", "\u201d")
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"\s+([.,;:])", r"\1", t)
    return t.strip("{} ")


ABBR = re.compile(r"(?<![A-Za-z])(?:et al|e\.g|i\.e|cf|vs|Figs?|Eqs?|Secs?|approx|resp|No|Art|Ch|pp?)\.$")
END = re.compile(r"[.!?][)\]\"'\u201d]*[\s\x01]+(?=[A-Z\\$\[(`\u201c])")


def sentences(seg, off):
    # splits one segment of raw text into sentence spans (absolute offsets)
    spans, start = [], 0
    for m in END.finditer(seg):
        head = seg[start:m.start() + 1]
        if ABBR.search(head):
            continue
        cut = m.end()
        spans.append((start, cut))
        start = cut
    if seg[start:].strip(SKIP + " \t\n"):
        spans.append((start, len(seg)))
    merged = []
    for a, b in spans:
        txt = seg[a:b]
        bare = txt
        for ca, cb, _, _ in reversed(parse_cites(txt)):
            bare = bare[:ca] + bare[cb:]
        if merged and len(re.findall(r"[A-Za-z]{2,}", bare)) < 3 and parse_cites(txt):
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    return [(a + off, b + off) for a, b in merged]


HEAD = re.compile(r"\\(section|subsection|subsubsection|paragraph)(\*?)\s*\{")
HARD = re.compile(r"\\item\b|\\caption\s*(?:\[[^\]]*\])?\{|\\(?:begin|end)\{(?:itemize|enumerate|figure|table|longtable|tabular|tabularx|landscape|center)\*?\}")
TABLE = re.compile(r"\\begin\{(longtable|tabularx|tabular)\*?\}")

rows, leftovers = [], {}
chapter = 0
for fname in FILES:
    raw = io.open(os.path.join(FROZEN, fname), encoding="utf-8").read().replace("\r\n", "\n")
    text, comments = mask(raw)
    line_of = lambda p: text.count("\n", 0, p) + 1
    # headings
    heads, sub, subsub = [], 0, 0
    for m in HEAD.finditer(text):
        e = match_brace(text, m.end() - 1)
        title = clean(text[m.end():e - 1])
        level, star = m.group(1), m.group(2)
        if level == "section":
            chapter += 1
            sub = subsub = 0
            num = str(chapter)
        elif level == "subsection":
            sub += 1
            subsub = 0
            num = "%d.%d" % (chapter, sub)
        elif level == "subsubsection":
            subsub += 1
            num = "%d.%d.%d" % (chapter, sub, subsub)
        else:
            num = ""
        heads.append((m.start(), e, level, chapter, (num + " " + title).strip()))
    # table spans
    tables = []
    for m in TABLE.finditer(text):
        e = text.find("\\end{" + m.group(1), m.end())
        tables.append((m.start(), e if e > 0 else len(text)))
    in_table = lambda p: next(((a, b) for a, b in tables if a <= p < b), None)
    # paragraphs: blank lines, headings and hard boundaries
    cuts = {0, len(text)}
    for m in re.finditer(r"\n[ \t]*(?=\n)", text):
        cuts.add(m.end())
    for a, e, *_ in heads:
        cuts.add(a)
        cuts.add(e)
    for m in HARD.finditer(text):
        cuts.add(m.start())
    cuts = sorted(cuts)
    units = []   # (start, end) of every sentence, in order, with paragraph id
    for pi in range(len(cuts) - 1):
        a, b = cuts[pi], cuts[pi + 1]
        if in_table(a) or not text[a:b].strip(SKIP + " \t\n"):
            continue
        for s in sentences(text[a:b], a):
            units.append((s[0], s[1], pi))
    seq = 0
    for ca, cb, cmd, flat in parse_cites(text):
        tab = in_table(ca)
        before = after = ""
        if tab:
            ra = text.rfind("\\\\", tab[0], ca)
            ra = ra + 2 if ra >= 0 else tab[0]
            rb = text.find("\\\\", cb, tab[1])
            rb = rb if rb >= 0 else tab[1]
            unit = clean(text[ra:rb], table=True)
            ua, ub = ra, rb
            others = [k for _, _, _, fl in parse_cites(text[ra:rb]) for k, _, _ in fl]
        else:
            idx = next((i for i, (a, b, _) in enumerate(units) if a <= ca < b), None)
            if idx is None:
                print("WARNING: no unit for citation at %s line %d" % (fname, line_of(ca)))
                continue
            ua, ub, pi = units[idx]
            unit = clean(text[ua:ub])
            others = [k for _, _, _, fl in parse_cites(text[ua:ub]) for k, _, _ in fl]
            bef, i = [], idx - 1
            while i >= 0 and units[i][2] == pi and not parse_cites(text[units[i][0]:units[i][1]]):
                bef.insert(0, clean(text[units[i][0]:units[i][1]]))
                i -= 1
            aft, i = [], idx + 1
            while i < len(units) and units[i][2] == pi and not parse_cites(text[units[i][0]:units[i][1]]):
                aft.append(clean(text[units[i][0]:units[i][1]]))
                i += 1
            before, after = " ".join(bef), " ".join(aft)
        head = [h for h in heads if h[0] <= ca]
        chap = head[-1][3] if head else chapter
        sec = next((h[4] for h in reversed(head) if h[2] in ("section", "subsection", "subsubsection")), "")
        l1, l2 = line_of(ua), line_of(ub)
        hint = " / ".join(comments[n] for n in range(l1, l2 + 1) if n in comments)[:300]
        for key, pre, post in flat:
            seq += 1
            rows.append({
                "id": "%d-%03d" % (chap, seq), "chapter": chap, "section": sec, "file": fname, "line": line_of(ca),
                "command": cmd, "key": key, "pages_cited": note(post), "prenote": note(pre),
                "claim_text": unit, "in_table": "yes" if tab else "",
                "other_keys": "; ".join(sorted(set(k for k in others if k != key))),
                "before": before, "after": after, "tex_comment": hint,
            })
            for c in re.findall(r"\\[A-Za-z]+", re.sub(r"\$[^$]*\$", "", unit)):
                leftovers[c] = leftovers.get(c, 0) + 1

# the sequence number restarts in every chapter
count = {}
for r in rows:
    count[r["chapter"]] = count.get(r["chapter"], 0) + 1
    r["id"] = "%d-%03d" % (r["chapter"], count[r["chapter"]])

cols = ["id", "chapter", "section", "file", "line", "command", "key", "pages_cited", "prenote", "claim_text",
        "in_table", "other_keys", "before", "after", "tex_comment"]
with io.open(os.path.join(ROOT, "ledger.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)

print("frozen commit:", io.open(os.path.join(FROZEN, "COMMIT.txt")).read().strip())
print("rows: %d | sources: %d" % (len(rows), len(set(r["key"] for r in rows))))
for ch in sorted(count):
    rs = [r for r in rows if r["chapter"] == ch]
    print("  chapter %d: %3d rows, %2d sources, %d with a page note (%s)"
          % (ch, len(rs), len(set(r["key"] for r in rs)), sum(1 for r in rs if r["pages_cited"]), rs[0]["file"]))
if leftovers:
    print("LaTeX commands left in claim texts outside math:", ", ".join("%s x%d" % kv for kv in sorted(leftovers.items())))
