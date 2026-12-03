# Source check: rules

The aim is one table that shows, for every citation in the report, where in the source the claim stands and
whether the source says what the report says. The table is [TABLE.md](TABLE.md).

## The one rule
A verdict counts only if it rests on what was read **in the source file, in the session that wrote the verdict**.
A `note.md`, a `% src:` comment, an abstract or an earlier verdict only says where to look. If the passage was not
read, there is no verdict.

## What a verdict holds
For each passage the verdict rests on (one `ev:` line each):
1. the page of the PDF and the page number printed on it,
2. an **anchor**: at most 8 words in a row, taken word for word from that page, so that anyone can search for it,
3. **what the source says**, in our own words. Never copy sentences from the source into the table.

Then the verdict word, a reason when the verdict is not `OK`, and who checked it and when.

| Verdict | Meaning |
|---|---|
| `OK` | The source says what the sentence says. |
| `REWORD` | Supported in substance, but a number, a term or the strength of the wording differs. |
| `OVERREACH` | The source supports less than the sentence says (generalised, stronger, or one part has no backing). |
| `WRONG` | The source says something else. |
| `NOT-IN-SOURCE` | Not found after searching; the `searched:` line lists what was searched for. |
| `SECONDARY` | The claim is another study's finding, which the source only reports; the original should be cited. A statistic that the source quotes with a reference of its own gets `OK`, and the `note:` line names where the source took it from. |
| `UNVERIFIABLE` | There is no file to read. |

When the citation names pages (`[p.~938]`), `page_note:` says whether those pages are right.

## What is checked
- Every part of the sentence the citation stands in, not only the part nearest the citation.
- Numbers, units, years, direction of an effect, and whether the source states it as a finding, an assumption or
  an example.
- The sentences around it when they plainly lean on the same citation (the ledger holds them as `before`/`after`).
- A sentence with several sources gets one row per source; each row says what that source backs.

## What is not done
- No change in the report. The table reports; the group decides. A `proposed:` line is a suggestion.
- No verdict from memory or from general knowledge of the field.

## Files
| File | What |
|---|---|
| `frozen/` | the chapters and `references.bib` as checked, with the thesis commit in `COMMIT.txt` |
| `ledger.csv` | one row per citation: id, place, key, pages cited, the sentence, context (`tools/ledger.py`) |
| `manifest.csv` | one row per source: what the library holds and a link (`tools/sources.py`) |
| `pages/` | source text with `=== pdf page N ===` markers; rebuilt by `tools/sources.py`, not in git |
| `verdicts/chN.txt` | the verdicts, written by hand |
| `TABLE.md` | the table, built by `tools/render.py` |

## Procedure for one chapter
1. `python -I tools/look.py <key> <words>` finds the passage; `python -I tools/look.py <key> --page N` prints a page.
2. Read the passage and enough around it to know what it refers to.
3. Write the block in `verdicts/chN.txt`.
4. `python -I tools/check.py` must print `no problems` (ids, keys, anchors on the stated pages, no copied sentences).
5. `python -I tools/render.py` rebuilds the table.

If the chapters change in Overleaf: copy the new files to `frozen/`, run `ledger.py` again and compare the
sentences of the rows that already have a verdict before trusting them.

## Verdict block
```
## 3-014
key: helseth2016
ev: 5 | 938 | <at most 8 words from the page> | <what the passage says, in our own words>
verdict: OK
page_note: ok
reason:
proposed:
confidence: high
checked: 2026-12-03 Claude with Anders
```
The four parts of an `ev:` line are pdf page, printed page (`-` if none), anchor, paraphrase. A web page saved as
text has `txt` as its page.
