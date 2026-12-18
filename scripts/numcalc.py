#!/usr/bin/env python3
"""Arithmetic for the numbers-made-clear skill. Every figure the skill shows goes through here.

Each command prints JSON with the exact result plus plain-language versions
(`words`, `rounded`) the skill can use straight away.

Commands:
  change OLD NEW [--unit £]         % and absolute change, in words
  share PART TOTAL                  what fraction PART is of TOTAL
  ratio A B                         A compared with B ("about 3 for every 2")
  round VALUE [--unit £]            friendly rounding (about £1.2 million)
  bars LABEL=VALUE ...              text bar chart
  sum VALUE ...                     total and average
  check-change OLD NEW CLAIMED_PCT  does a stated % change match?
  extract "TEXT"                    pull every number out of a draft
  summarise FILE.csv --col C [--by G] [--trend]  totals by group, top/bottom, first-vs-last
Stdlib only.
"""
import argparse, csv, json, math, re, sys
from fractions import Fraction

FRACTION_WORDS = [
    (Fraction(1, 10), "a tenth"), (Fraction(1, 5), "a fifth"), (Fraction(1, 4), "a quarter"),
    (Fraction(1, 3), "a third"), (Fraction(1, 2), "half"), (Fraction(2, 3), "two thirds"),
    (Fraction(3, 4), "three quarters"),
]
MULTIPLE_WORDS = {2: "doubled", 3: "tripled", 4: "quadrupled"}


def num(s):
    s = str(s).replace(",", "").replace("£", "").replace("$", "").replace("€", "").strip()
    if s.endswith("%"):
        s = s[:-1]
    return float(s)


def friendly_round(v, unit=""):
    a = abs(v)
    sign = "-" if v < 0 else ""
    if a >= 1e9:
        txt = f"{a/1e9:.1f}".rstrip("0").rstrip(".") + " billion"
    elif a >= 1e6:
        txt = f"{a/1e6:.1f}".rstrip("0").rstrip(".") + " million"
    elif a >= 10_000:
        txt = f"{round(a/1000):,}k"
    elif a >= 1000:
        txt = f"{a/1000:.1f}".rstrip("0").rstrip(".") + "k"
    elif a >= 100:
        txt = f"{round(a, -1):,.0f}"
    elif a >= 10:
        txt = f"{round(a):,.0f}"
    else:
        txt = f"{a:.1f}".rstrip("0").rstrip(".")
    return f"about {sign}{unit}{txt}"


def exact(v, unit=""):
    if float(v).is_integer():
        return f"{'-' if v < 0 else ''}{unit}{abs(v):,.0f}"
    return f"{'-' if v < 0 else ''}{unit}{abs(v):,.2f}"


def nearest_fraction(x):
    """Return (Fraction, words) for the closest everyday fraction to x (0<x<1),
    with an honest qualifier: 'about', 'a bit more than' or 'a bit less than'."""
    frac, words = min(FRACTION_WORDS, key=lambda fw: abs(float(fw[0]) - x))
    gap = x - float(frac)
    if abs(gap) <= 0.025:
        q = "about"
    elif gap > 0:
        q = "a bit more than"
    else:
        q = "a bit less than"
    return frac, f"{q} {words}"


def change_words(old, new):
    if old == 0:
        return "started from zero, so a percentage change isn't meaningful"
    r = new / old
    if math.isclose(r, 1, rel_tol=0.02):
        return "stayed about the same"
    if r > 1:
        nearest_mult = round(r)
        if nearest_mult >= 2 and abs(r - nearest_mult) / nearest_mult < 0.08:
            return f"roughly {MULTIPLE_WORDS.get(nearest_mult, f'went up {nearest_mult} times')}"
        if r >= 2:
            return f"went up about {r:.1f} times"
        frac, words = nearest_fraction(r - 1)
        return f"went up by {words}"
    frac, words = nearest_fraction(1 - r)
    if r < 0.08:
        return "dropped to almost nothing"
    if words == "about half":
        return "roughly halved"
    return f"went down by {words}"


def cmd_change(a):
    old, new = num(a.old), num(a.new)
    diff = new - old
    pct = None if old == 0 else diff / abs(old) * 100
    out = {
        "old": old, "new": new, "difference": diff,
        "pct_change": None if pct is None else round(pct, 1),
        "direction": "up" if diff > 0 else "down" if diff < 0 else "same",
        "words": change_words(old, new),
        "rounded": f"from {friendly_round(old, a.unit)} to {friendly_round(new, a.unit)[6:]}",
        "exact": f"from {exact(old, a.unit)} to {exact(new, a.unit)}, "
                 f"{'an increase' if diff >= 0 else 'a decrease'} of {exact(abs(diff), a.unit)}"
                 + ("" if pct is None else f" ({pct:+.1f}%)"),
    }
    if pct is not None and old > 0 and new > 0:
        out["multiple"] = round(new / old, 2)
    return out


def cmd_share(a):
    part, total = num(a.part), num(a.total)
    if total == 0:
        return {"error": "total is zero"}
    x = part / total
    out = {"part": part, "total": total, "pct": round(x * 100, 1)}
    if 0 < x < 1:
        frac, words = nearest_fraction(x)
        out["words"] = words
        # "1 in N" for small shares
        if x < 0.34:
            out["one_in_n"] = f"about 1 in {round(1/x)}"
    elif x >= 1:
        out["words"] = f"about {x:.1f} times the total (check the numbers)"
    return out


def cmd_ratio(a):
    A, B = num(a.a), num(a.b)
    if B == 0:
        return {"error": "second number is zero"}
    r = A / B
    f = Fraction(r).limit_denominator(10)
    return {"a": A, "b": B, "ratio": round(r, 3),
            "words": f"about {f.numerator} for every {f.denominator}" if f.denominator > 1
                     else f"about {f.numerator} times as much",
            "exact": f"{exact(A)} : {exact(B)} = {r:.3f}"}


def cmd_round(a):
    v = num(a.value)
    return {"value": v, "rounded": friendly_round(v, a.unit), "exact": exact(v, a.unit)}


def cmd_bars(a, width=24):
    pairs = []
    for p in a.pairs:
        label, _, val = p.rpartition("=")
        pairs.append((label, num(val)))
    top = max(abs(v) for _, v in pairs) or 1
    lw = max(len(l) for l, _ in pairs)
    lines = [f"{l.ljust(lw)}  {'█' * max(1, round(abs(v) / top * width)) if v else ''}" for l, v in pairs]
    return {"chart": "\n".join(lines), "note": "Bars are to scale and start at zero."}


def cmd_sum(a):
    vals = [num(v) for v in a.values]
    t = sum(vals)
    return {"count": len(vals), "total": t, "average": round(t / len(vals), 2),
            "total_rounded": friendly_round(t, a.unit), "total_exact": exact(t, a.unit)}


def cmd_check_change(a):
    res = cmd_change(argparse.Namespace(old=a.old, new=a.new, unit=""))
    claimed = num(a.claimed)
    actual = res["pct_change"]
    if actual is None:
        return {"verdict": "Can't tell", "reason": "old value is zero"}
    ok = abs(actual - claimed) <= max(0.5, abs(actual) * 0.02)
    out = {"claimed_pct": claimed, "actual_pct": actual, "verdict": "Adds up" if ok else "Doesn't add up"}
    if not ok:
        pp = num(a.new) - num(a.old)
        if abs(pp - claimed) < 0.5:
            out["likely_mixup"] = ("The claim matches the difference in points, not the % change. "
                                   "If these are rates, say 'percentage points'.")
    return out


NUM_RE = re.compile(r"(?<![\w.])([£$€]?\s?-?\d[\d,]*(?:\.\d+)?\s?(?:%|k|m|bn|million|billion|pp)?)", re.I)


def cmd_extract(a):
    found = []
    for m in NUM_RE.finditer(a.text):
        s, e = m.span(1)
        found.append({"value": m.group(1).strip(),
                      "context": a.text[max(0, s - 40): e + 40].replace("\n", " ").strip()})
    return {"count": len(found), "numbers": found}


def cmd_summarise(a):
    with open(a.file, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        return {"error": "no rows"}
    if a.col not in rows[0]:
        return {"error": f"column '{a.col}' not found", "columns": list(rows[0].keys())}
    out = {"rows": len(rows), "columns": list(rows[0].keys())}
    vals = [num(r[a.col]) for r in rows if str(r[a.col]).strip()]
    out["total"] = sum(vals)
    out["total_rounded"] = friendly_round(out["total"], a.unit)
    out["average"] = round(out["total"] / len(vals), 2)
    if a.by:
        groups = {}
        for r in rows:
            if str(r[a.col]).strip():
                groups.setdefault(r[a.by], []).append(num(r[a.col]))
        totals = {g: sum(v) for g, v in groups.items()}
        ranked = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
        out["by_group"] = [{"group": g, "total": t, "share_pct": round(t / out["total"] * 100, 1),
                            "rounded": friendly_round(t, a.unit)} for g, t in ranked]
        out["top"], out["bottom"] = ranked[0][0], ranked[-1][0]
        # trend only when the groups are time periods (pass --trend); order = as listed in file
        order = list(dict.fromkeys(r[a.by] for r in rows))
        if a.trend and len(order) >= 2:
            out["first_vs_last"] = cmd_change(argparse.Namespace(
                old=totals[order[0]], new=totals[order[-1]], unit=a.unit))
            out["first_vs_last"]["from"], out["first_vs_last"]["to"] = order[0], order[-1]
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("change"); c.add_argument("old"); c.add_argument("new"); c.add_argument("--unit", default="")
    c = sp.add_parser("share"); c.add_argument("part"); c.add_argument("total")
    c = sp.add_parser("ratio"); c.add_argument("a"); c.add_argument("b")
    c = sp.add_parser("round"); c.add_argument("value"); c.add_argument("--unit", default="")
    c = sp.add_parser("bars"); c.add_argument("pairs", nargs="+")
    c = sp.add_parser("sum"); c.add_argument("values", nargs="+"); c.add_argument("--unit", default="")
    c = sp.add_parser("check-change"); c.add_argument("old"); c.add_argument("new"); c.add_argument("claimed")
    c = sp.add_parser("extract"); c.add_argument("text")
    c = sp.add_parser("summarise"); c.add_argument("file"); c.add_argument("--col", required=True)
    c.add_argument("--by"); c.add_argument("--unit", default="")
    c.add_argument("--trend", action="store_true", help="--by column is time periods; compare first vs last")
    a = p.parse_args()
    fn = {"change": cmd_change, "share": cmd_share, "ratio": cmd_ratio, "round": cmd_round,
          "bars": cmd_bars, "sum": cmd_sum, "check-change": cmd_check_change,
          "extract": cmd_extract, "summarise": cmd_summarise}[a.cmd]
    print(json.dumps(fn(a), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
