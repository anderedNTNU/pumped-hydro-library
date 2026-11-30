# usage: notation.py <thesis Sections dir> <out dir>
# Applies the common-notation edits to copies of 03_theory.tex, 06_mathematical_model.tex and 07_method.tex and
# writes them to <out dir>. Passing the Sections dir itself as <out dir> edits the files in place.
# Every edit must match the stated number of times, so nothing else is touched.
import io
import os
import re
import sys

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
log = []


def read(name):
    return io.open(os.path.join(src, name), encoding="utf-8", newline="").read().replace("\r\n", "\n")


def write(name, t):
    io.open(os.path.join(out, name), "w", encoding="utf-8", newline="\n").write(t)


def rep(t, old, new, name, count=1, exact=False):
    if exact:
        n = t.count(old)
        assert n == count, (name, n)
        log.append(name)
        return t.replace(old, new)
    pat = re.compile(r"\s+".join(re.escape(p) for p in old.split()))
    n = len(pat.findall(t))
    assert n == count, (name, n)
    log.append(name)
    return pat.sub(lambda m: new, t)


# ------------------------------------------------------------------ theory
T = read("03_theory.tex")
T = rep(T, r"an immediate return $f_s(z_s,x_s)$", r"an immediate return $\Pi_s(z_s,x_s)$", "T1a immediate return in the text")
T = rep(T, r"F_s(z_s)=\max_{x_s}\Bigl\{f_s(z_s,x_s)+\beta\,F_{s+1}(z_{s+1})\Bigr\}",
        r"F_s(z_s)=\max_{x_s}\Bigl\{\Pi_s(z_s,x_s)+\beta\,F_{s+1}(z_{s+1})\Bigr\}", "T1b DP recursion")
T = rep(T, r"F_s(z_s,\xi_s)=\max_{x_s}\Bigl\{f_s(z_s,x_s,\xi_s)+",
        r"F_s(z_s,\xi_s)=\max_{x_s}\Bigl\{\Pi_s(z_s,x_s,\xi_s)+", "T1c SDP recursion")
T = rep(T, r"transition probabilities $\pi_{mm'}$ from state $m$ to state $m'$, the recursion can be written as",
        r"transition probabilities $\pi^s_{mm'}$ from state $m$ in stage $s$ to state $m'$ in stage $s+1$, the recursion can be written as",
        "T2 transition probabilities with the stage")
T = rep(T, r"F_s(z_s,m)=\max_{x_s}\Bigl\{f_s(z_s,x_s,m)+\beta\sum_{m'}\pi_{mm'}\,F_{s+1}(z_{s+1},m')\Bigr\}.",
        r"F_{s,m}(z_s)=\max_{x_s}\Bigl\{\Pi_{s,m}(z_s,x_s)+\beta\sum_{m'}\pi^s_{mm'}\,F_{s+1,m'}(z_{s+1})\Bigr\}.",
        "T3 Markov recursion indexed as in the model")
T = rep(T, r"\max & f_s(z_s,x_s,\xi_s)+\beta\,\alpha\\[1ex]", r"\max & \Pi_s(z_s,x_s,\xi_s)+\alpha\\[1ex]",
        "T4 stage problem with the discount factor in the cuts")
T = rep(T, r"The variable $\alpha$ represents the expected value of the later stages and is bounded from above by the cuts.",
        r"The variable $\alpha$ represents the discounted expected value of the later stages and is bounded from above by the cuts.",
        "T5a alpha is discounted")
T = rep(T, r"The cut has the value $\hat{Q}_{\ell}=\sum_{j}p_j\hat{F}_j$ and the slope $\lambda_{\ell}=\sum_{j}p_j\lambda_j$",
        r"The cut has the value $\hat{Q}_{\ell}=\beta\sum_{j}p_j\hat{F}_j$ and the slope $\lambda_{\ell}=\beta\sum_{j}p_j\lambda_j$",
        "T5b cut value and slope with the discount factor")
T = rep(T, "\n\n% NEW (Claude, 2026-11-29, Anders): single-cut against multicut",
        "\n% CHANGED (Claude, 2026-11-30, Anders): the discount factor is placed in the cut value and slope, as in chapter 7 and the code."
        "\n% This placement is ours. pereira1991 give the construction on pp. 365-367 and have the discount factor in the recursion (28a), p. 370."
        "\nThe discount factor is included in the cut, so that $\\alpha$ enters the objective function directly.\n\n% NEW (Claude, 2026-11-29, Anders): single-cut against multicut",
        "T5c sentence on the discount factor", exact=True)
T = rep(T, r"has the value $\hat{Q}_{\ell}=\sum_{m'}\pi_{mm'}\hat{F}_{m'}$ and the slope $\lambda_{\ell}=\sum_{m'}\pi_{mm'}\lambda_{m'}$, where $\hat{F}_{m'}$ and $\lambda_{m'}$ are obtained",
        r"has the value $\hat{Q}_{\ell}=\beta\sum_{m'}\pi^s_{mm'}\hat{F}_{s+1,m'}$ and the slope $\lambda_{\ell}=\beta\sum_{m'}\pi^s_{mm'}\lambda_{s+1,m'}$, where $\hat{F}_{s+1,m'}$ and $\lambda_{s+1,m'}$ are obtained",
        "T6 Markov cut formulas as in the method chapter")
T = rep(T, r"to obtain the upper bound $\overline{z}$}", r"to obtain the upper bound $U_n$}", "T7 upper bound in the two figures", count=2)
# T8: one hat style (wide), outside comment lines
lines, n_hat = T.split("\n"), 0
for i, line in enumerate(lines):
    if line.lstrip().startswith("%"):
        continue
    code, sep, comment = line, "", ""
    m = re.search(r"(?<!\\)%", line)
    if m:
        code, sep, comment = line[:m.start()], "%", line[m.end():]
    n_hat += code.count("\\hat{")
    lines[i] = code.replace("\\hat{", "\\widehat{") + sep + comment
T = "\n".join(lines)
log.append("T8 wide hats (%d places)" % n_hat)
write("03_theory.tex", T)

# ------------------------------------------------------------------ model
A = read("06_mathematical_model.tex")
A = rep(A, r"""The long-term problem is written as a dynamic programming recursion over
the weeks.""",
        r"""The long-term problem is written as a dynamic programming recursion over
the weeks. It is the recursion in Eq.~\eqref{eq:sdp_markov}, with the
reservoir volume as the state $z_s$ and the weekly profit $\Pi_{s,m}$ as
the immediate return.""", "M3a link from the model to the theory")
write("06_mathematical_model.tex", A)

# ------------------------------------------------------------------ method
B = read("07_method.tex")
B = rep(B, r"$z_{s,m}$ & Objective value of the subproblem of week $s$ in state $m$ & [EUR]\\",
        r"$\widehat F_{s,m}$ & Optimal value of the subproblem of week $s$ in state $m$ & [EUR]\\", "M1a table row")
B = rep(B, r"$\widehat z_\ell$ & Discounted expected value of the following week's subproblems at the trial volume of cut $\ell$ & [EUR]\\",
        r"$\widehat Q_\ell$ & Value of cut $\ell$ at its trial volume, the discounted expected value of the following week's subproblems & [EUR]\\",
        "M2a table row")
B = rep(B, " & z_{s,m}=\n", " & \\widehat F_{s,m}=\n", "M1b subproblem objective", exact=True)
B = rep(B, r"\widehat z_\ell+\lambda_\ell\bigl(v_{s,T,m}-\widehat v_\ell\bigr)",
        r"\widehat Q_\ell+\lambda_\ell\bigl(v_{s,T,m}-\widehat v_\ell\bigr)", "M2b cut constraint")
B = rep(B, r"\bigl[\widehat z_\ell+\lambda_\ell(V-\widehat v_\ell)\bigr]",
        r"\bigl[\widehat Q_\ell+\lambda_\ell(V-\widehat v_\ell)\bigr]", "M2c cut approximation")
B = rep(B, r"the optimal value $z_{s+1,m'}$ and the dual value", r"the optimal value $\widehat F_{s+1,m'}$ and the dual value",
        "M1c optimal value in the text")
B = rep(B, r"\widehat z_\ell=\beta\sum_{m'\in\mathcal M}\pi^s_{mm'}\,z_{s+1,m'},",
        r"\widehat Q_\ell=\beta\sum_{m'\in\mathcal M}\pi^s_{mm'}\,\widehat F_{s+1,m'},", "M1d cut coefficients")
B = rep(B, r"Store the value $z_{s,m'}$ and the", r"Store the value $\widehat F_{s,m'}$ and the", "M1e algorithm")
B = rep(B, r"the weekly model is extended with the approximated future profit:",
        r"the weekly model is extended with the approximated future profit, as in the stage problem in Eq.~\eqref{eq:sddp_stage}:",
        "M3b link from the method to the theory")
write("07_method.tex", B)

left = {n: len(re.findall(p, t)) for n, p, t in [
    ("f_s left in theory", r"f_s\(", T), ("z_{s left in method", r"(?<![a-zA-Z\\])z_\{s", B),
    ("widehat z left in method", r"widehat z", B), ("pi_{mm'} without stage in theory", r"\\pi_\{mm'\}", T)]}
print(len(log), "edits:", *log, sep="\n  ")
print(left)
