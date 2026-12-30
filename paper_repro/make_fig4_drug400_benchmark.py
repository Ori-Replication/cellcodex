#!/usr/bin/env python3
"""Render and check the 400-drug benchmark with the Figure 3 SVG styles."""
from __future__ import annotations

from collections import Counter
import json
from math import isclose
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from _render import DATA_PATH, render_figure
from make_fig1_architecture import (
    NAVY, TEAL, CORAL, SLATE, LINE, WHITE, MIST, rect, dot, path, label,
)
from make_fig3_gene560_benchmark import WIDTH, HEIGHT, PW, center, vertical, grid, key

STEM = "fig4_drug400_benchmark"
BASE = 373
DARK, LIGHT, SEA, ROSE = "#617F9F", "#B4C9DF", "#80C4B9", "#FDF6F4"
DIRECT, BOOK, SYS, CHEM, STATE, MLP, RIDGE, PIE, CELL = OVERVIEW = (
    "Direct LLM", "Static Textbook", "Systema", "chemCPA", "Arc STATE",
    "VCC-MLP", "BioEmb-Ridge", "Arc PIE", "CellCodex",
)
PROMPT = "Prompt-Ridge"
PAIRS = DIRECT, BOOK, STATE, CHEM, PIE, RIDGE, PROMPT, CELL
SPLITS = CHEM, STATE, RIDGE, PIE, CELL
SUBSET = STATE, PIE, CELL
COLOR = {CHEM: "#C2D0E0", STATE: "#94A3B8", RIDGE: SLATE, PIE: "#95B9E2", CELL: TEAL}
LINES = ("A-172", "A498", "BT-474", "HCT15", "HepG2/C3A", "LOX-IMVI",
         "PANC-1", "SW480", "A549", "HT-29")
TRAIN, HELD = "drug_unseen_200", "drug_ood_cl_200"
REGIMES = ("Unseen-Target", "Unseen-Line", "Dual-Unseen")
QUADS = ("id_unseen", "ood_cl_seen", "double_ood")
FIELDS = {"Dir-F1": "dir_f1", "SpecF1": "spec_f1", "P@20": "p20",
          "Cent-PDS": "cent_pds", "Size-Corr": "scale_sp"}


def load():
    data = json.loads((DATA_PATH).read_text())["drug400"]
    mac, suites, rows = data["macro"], data["per_suite"], data["scale_rows"]
    names = {
        DIRECT: "GPT-6.3-Astra (Direct)", BOOK: "Static Textbook (N=160)", SYS: "Systema-Mean (Full)",
        STATE: "Arc STATE-DEHead (Full)", PIE: "Arc PIE-PerceiverIO (Full)",
        **{m: m + " (Full)" for m in (CHEM, MLP, RIDGE, PROMPT)},
    }
    names[CELL] = CELL
    assert len(rows) == 400 and set(suites) == {TRAIN, HELD}
    assert Counter(r["quad"] for r in rows) == dict(zip(QUADS, (200, 100, 100)))
    for suite, lines in [(TRAIN, LINES[:8]), (HELD, LINES[8:])]:
        sample = [r for r in rows if r["suite"] == suite]
        assert len(sample) == 200 and {r["cl"] for r in sample} == set(lines)
        assert all(suites[suite][n]["n"] == 200 for n in names.values())
    macro = {m: mac[n] for m, n in names.items()}
    train, held = ({m: suites[s][n] for m, n in names.items()} for s in (TRAIN, HELD))
    for m in names:
        for f in FIELDS.values():
            assert isclose(macro[m][f], (train[m][f] + held[m][f])/2, abs_tol=1e-12)
    for metric in ("Cent-PDS", "Size-Corr"):
        f = FIELDS[metric]
        assert macro[CELL][f] > max(v[f] for k, v in mac.items() if k != names[CELL])
    for cl in LINES[:8]:
        assert all(train[CELL]["by_cl"][cl]["f1"] > train[m]["by_cl"][cl]["f1"]
                   for m in (STATE, PIE))
    return macro, train, held


def panel(letter, title, note, content):
    x = 8 if letter in "ac" else 736
    y = 6 if letter in "ab" else 460
    # Keep the full-length titles at 23 px. Align the four notes with the keys.
    return (f'<g id="{letter}" transform="translate({x} {y})" data-panel="{PW} 434">'
            + label(2, 30, letter, 31, NAVY, True)
            + label(37, 30, title, 23, NAVY, True)
            + rect(0, 48, PW, 36, MIST, r=8)
            + label(PW-15, 71.5, note, 16, TEAL, True, "end")
            + content + '</g>')


def category(x, name, display=None):
    lines = display or {BOOK: "Static\nTextbook", RIDGE: "BioEmb-\nRidge",
                        PROMPT: "Prompt-\nRidge", DIRECT: "Direct\nLLM"}.get(name, name)
    return "".join(center(x, BASE+25+19*i, part, 14.5, TEAL if name == CELL else NAVY, name == CELL)
                   for i, part in enumerate(lines.split("\n")))


def mark(group, model, metric, value, body):
    return (f'<g data-group="{group}" data-model="{model}" data-metric="{metric}" '
            f'data-value="{value}">{body}</g>\n')


def fmt(metric, value):
    if metric == "P@20":
        return f"{value:.1f}%"
    if metric in ("Cent-PDS", "Size-Corr"):
        return f"{value:.3f}"
    return f"{value:.1f}"


def bar(group, model, metric, value, x, width, scale, color, labels=None, dx=0):
    h = scale*value
    body = rect(x-width/2, BASE-h, width, h, color, r=0)
    if labels is not None:
        tx, ty = x+dx, BASE-h-8
        labels.append((tx, ty))
        ink = CORAL if metric == "Size-Corr" else TEAL if model == CELL else SLATE
        body += center(tx, ty, fmt(metric, value), 16 if model == CELL else 15, ink, model == CELL)
    return mark(group, model, metric, value, body)


def overview(macro):
    s = key(18, DARK, "Dir-F1") + key(121, LIGHT, "SpecF1")
    s += path("M236 66 H264", CORAL, 2.4) + dot(250, 66, 5, CORAL, WHITE, 1.4)
    s += label(273, 71.5, "P@20", 15.5, CORAL, True)
    # Nine shared category centers. Precision has its own linear strip above F1.
    points = [(90+i*71, 175-macro[m]["p20"]*.92) for i, m in enumerate(OVERVIEW)]
    s += path("M"+" L".join(f"{x} {y}" for x, y in points), CORAL, 2.4,
              extra='data-trace="precision"')
    labels = []
    for m, (x, y) in zip(OVERVIEW, points):
        cc = m == CELL
        p = macro[m]["p20"]
        point = dot(x, y, 6.5 if cc else 5, CORAL, WHITE, 1.6)
        point += center(x, y-(16 if m == BOOK else 12), fmt("P@20", p), 17 if cc else 15, CORAL, cc)
        s += mark("macro", m, "P@20", p, point)
        for j, metric in enumerate(("Dir-F1", "SpecF1")):
            value = macro[m][FIELDS[metric]]
            fill = (TEAL, SEA)[j] if cc else (DARK, LIGHT)[j]
            s += bar("macro", m, metric, value, x+(-13 if not j else 13), 22, 6.4, fill,
                     labels if cc or not j or value == 0 else None, 4 if cc and j else 0)
        if m == DIRECT:
            s += category(x-13, m, "GPT-6.3-Astra\n(Direct)")
        else:
            s += category(x, m, "Arc\nSTATE" if m == STATE else None)
    s = grid(55, BASE, 6.4, range(0, 31, 5), "F1 score", labels) + s
    return panel("a", "Chemical Perturbation Performance", "400 drugs · 2-suite macro", s)


def generalization(train, held):
    s = path("M512 56 V76", LINE, 1)
    for x, m in zip((12, 105, 206, 332, 411), SPLITS):
        s += rect(x, 59.5, 13, 13, COLOR[m], r=1.5)
        s += label(x+18, 71.5, m, 15, TEAL if m == CELL else SLATE, m == CELL)
    labels = []
    for i, group in enumerate(REGIMES):
        cx = 162+212*i
        for j, m in enumerate(SPLITS):
            v = train[m]["dir_f1"] if not i else held[m]["by_quad"][QUADS[i]]["f1"]
            s += bar(group, m, "Dir-F1", v, cx+33*(j-2), 29, 6.5, COLOR[m],
                     labels if m == CELL else None, 3)
        s += center(cx, BASE+25, group, 16.5, NAVY, True)
        s += center(cx, BASE+46, "(n=200, 8 CLs)" if not i else "(n=100, A549/HT-29)", 15.5)
    s = grid(56, BASE, 6.5, range(0, 41, 5), "Dir-F1", labels) + s
    return panel("b", "Generalization Across Drug & Cell-Line Splits", "3 evaluation regimes", s)


def discrimination(macro):
    warm = "#E5A18F"
    s = ""
    for x, metric, fill in ((18, "Cent-PDS", DARK), (257, "Size-Corr", warm)):
        best = fmt(metric, macro[CELL][FIELDS[metric]])
        s += key(x, fill, f"{metric} (#1 = {best})")
    s += vertical(17, 243, "Cent-PDS")
    s += ('<g transform="translate(690 243) rotate(-90)">'
          + center(0, 0, "DEG-Count Correlation (Size-Corr)", 15.5, CORAL, True) + '</g>')
    labels = []
    for i, m in enumerate(PAIRS):
        cx = 96 + 72*i
        for j, metric in enumerate(("Cent-PDS", "Size-Corr")):
            color = (TEAL, CORAL)[j] if m == CELL else (DARK, warm)[j]
            s += bar("macro", m, metric, macro[m][FIELDS[metric]], cx+(-16 if not j else 16),
                     23, (260, 520)[j], color, labels, 3 if j else 0)
        s += category(cx, m, "Arc\nSTATE" if m == STATE else None)
    # Both axes start at zero. Each horizontal rule denotes 0.2 left and 0.1 right.
    rules = ""
    for i in range(6):
        y = BASE-52*i
        rules += label(49, y+5, f"{i/5:.1f}", 15, SLATE, False, "end")
        rules += label(647, y+5, f"{i/10:.1f}", 15, CORAL)
        x0 = 59
        for x, ty in sorted(labels):
            if ty-17 <= y <= ty+6:
                if x-23 > x0:
                    rules += path(f"M{x0} {y} H{x-23}", "#E2E8F0", 1)
                x0 = x+23
        if x0 < 637:
            rules += path(f"M{x0} {y} H637", "#E2E8F0" if i else LINE, 1 if i else 1.3)
    return panel("c", "Perturbation Discrimination & DEG-Count Correlation",
                 "400 drugs · #1 on both", rules+s)


def by_line(train, held):
    s = "".join(key(x, COLOR[m], m, m == CELL) for x, m in zip((18, 162, 284), SUBSET))
    widths = (55, 53, 56, 54, 87, 74, 60, 57, 70, 70)
    divider = 56 + sum(widths[:8])
    right = 56 + sum(widths)
    s += '<g class="zone">' + rect(divider, 95, right-divider, BASE-95, ROSE, r=0) + '</g>'
    s += grid(56, BASE, 5.7, range(0, 41, 10), "Dir-F1", [])
    s += path(f"M{divider} 96 V{BASE}", "#94A3B8", 1.4, extra='stroke-dasharray="5 5"')
    s += center((56+divider)/2, 119, "Training cell lines", 15, NAVY, True)
    s += center((divider+right)/2, 119, "Unseen cell lines", 15, NAVY, True)
    left = 56
    for i, (cl, w) in enumerate(zip(LINES, widths)):
        cx = left+w/2
        left += w
        for j, m in enumerate(SUBSET):
            v = (train if i < 8 else held)[m]["by_cl"][cl]["f1"]
            s += bar(cl, m, "Dir-F1", v, cx+15*(j-1), 12.5, 5.7, COLOR[m])
        s += center(cx, BASE+25, cl, 14.5, NAVY)
    return panel("d", "Per-Cell-Line Dir-F1 Across All 10 Cancer Lines", "8/8 training CLs won", s)


def html(macro, train, held):
    body = "\n".join((overview(macro), generalization(train, held),
                      discrimination(macro), by_line(train, held)))
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>CellCodex | Chemical perturbation benchmark</title>
<style>
@page {{size:{WIDTH}px {HEIGHT}px; margin:0}}
html,body,svg {{width:{WIDTH}px;height:{HEIGHT}px;margin:0;display:block;background:white}}
svg {{font-family:'Liberation Sans',Arial,sans-serif;stroke-linecap:round;stroke-linejoin:round;
     text-rendering:geometricPrecision;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
text {{white-space:pre}}
</style>
<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
aria-label="Tahoe-100M chemical perturbation benchmark across 400 drugs and 10 cancer cell lines.">
{body}
</svg></body></html>"""


CHECK = """() => {
  const issues = [], marks = [], svg = document.querySelector('svg');
  const bounds = n => n.getBoundingClientRect();
  const overlap = (a,b,p=1) => a.left < b.right+p && a.right+p > b.left &&
                                a.top < b.bottom+p && a.bottom+p > b.top;
  const inside = (a,b,p=0) => a.left-p>=b.left && a.top-p>=b.top &&
                               a.right+p<=b.right && a.bottom+p<=b.bottom;
  const name = n => n.textContent || n.outerHTML.slice(0,75);
  const panels = [];
  for (const panel of svg.querySelectorAll('[data-panel]')) {
    const {e,f} = panel.getScreenCTM();
    const box = new DOMRect(e,f,...panel.dataset.panel.split(' ').map(Number));
    if (!inside(box,bounds(svg)) || panels.some(p=>overlap(box,p)))
      issues.push(['panel clipped or overlapping',panel.id]);
    panels.push(box);
    const labels = [...panel.querySelectorAll('text')];
    const symbols = [...panel.querySelectorAll('circle,rect:not([width="696"]):not(.zone rect)')];
    for (const n of panel.querySelectorAll('rect,circle,text,path')) {
      const style = getComputedStyle(n);
      const pad = style.stroke==='none' ? 0 : parseFloat(style.strokeWidth)/2;
      if (!inside(bounds(n),box,pad)) issues.push([panel.id,'clipped',name(n)]);
    }
    for (const [i,el] of [...labels,...symbols].entries()) {
      for (const n of [...labels,...symbols].slice(i+1))
        if (overlap(bounds(el),bounds(n))) issues.push([panel.id,name(el),name(n)]);
    }
    for (const line of panel.querySelectorAll('path')) {
      const matrix = line.getScreenCTM(), boxes = labels.map(bounds);
      const pad = parseFloat(getComputedStyle(line).strokeWidth)/2+1;
      for (let i=0;i<=line.getTotalLength();i+=.5) {
        const p = line.getPointAtLength(i).matrixTransform(matrix);
        const j = boxes.findIndex(b=>p.x>=b.left-pad && p.x<=b.right+pad &&
                                   p.y>=b.top-pad && p.y<=b.bottom+pad);
        if (j>=0) {issues.push([panel.id,name(line),name(labels[j])]);break}
      }
    }
    for (const g of panel.querySelectorAll('[data-value]')) {
      const el = g.querySelector('rect,circle'), r = bounds(el);
      marks.push({panel:panel.id, ...g.dataset, kind:el.tagName,
        x:r.x-e+r.width/2, y:r.y-f+(el.tagName==='circle'?r.height/2:0),
        height:r.height, text:g.textContent});
    }
  }
  return {labels:svg.querySelectorAll('text').length, marks, issues,
          trace:svg.querySelector('[data-trace]').getAttribute('d')};
}"""


def audit(result, macro, train, held):
    # Read back geometry from the browser, using tick intervals to recover scores.
    expected = {}
    for m in OVERVIEW:
        for metric, field in (("Dir-F1", "dir_f1"), ("SpecF1", "spec_f1"), ("P@20", "p20")):
            expected["a", "macro", m, metric] = macro[m][field]
    for m in SPLITS:
        expected["b", "Unseen-Target", m, "Dir-F1"] = train[m]["by_quad"]["id_unseen"]["f1"]
        expected["b", "Unseen-Line", m, "Dir-F1"] = held[m]["by_quad"]["ood_cl_seen"]["f1"]
        expected["b", "Dual-Unseen", m, "Dir-F1"] = held[m]["by_quad"]["double_ood"]["f1"]
    for m in PAIRS:
        expected["c", "macro", m, "Cent-PDS"] = macro[m]["cent_pds"]
        expected["c", "macro", m, "Size-Corr"] = macro[m]["scale_sp"]
    for m in SUBSET:
        for suite in (train, held):
            for cl, row in suite[m]["by_cl"].items():
                expected["d", cl, m, "Dir-F1"] = row["f1"]
    assert len(result["marks"]) == len(expected) == 88
    points, bars = [], Counter()
    for obj in result["marks"]:
        panel, group, model, metric = k = tuple(obj[f] for f in ("panel", "group", "model", "metric"))
        value = expected.pop(k)
        assert value == float(obj["value"]), k
        if metric == "P@20":
            assert obj["kind"] == "circle"
            actual = (175-obj["y"])/.92
            points.append((obj["x"], obj["y"]))
        else:
            assert obj["kind"] == "rect"
            bars[panel] += 1
            assert abs(obj["y"] + obj["height"] - BASE) < 1e-4, k
            unit = {"a": 32/5, "b": 32.5/5, "c": 52/(.2 if metric == "Cent-PDS" else .1),
                    "d": 57/10}[panel]
            actual = obj["height"]/unit
        assert abs(actual-value) < 1e-4, (k, value, actual)
        annotated = (panel == "c" or (panel == "b" and model == CELL) or
                     (panel == "a" and (model == CELL or metric != "SpecF1" or value == 0)))
        assert obj["text"] == (fmt(metric, value) if annotated else ""), k
    assert not expected and bars == dict(a=18, b=15, c=16, d=30)
    vertices = [tuple(map(float, s.split())) for s in result["trace"][1:].split(" L")]
    assert len(points) == len(vertices) == 9
    for point, vertex in zip(points, vertices):
        assert all(abs(x-y) < 1e-4 for x, y in zip(point, vertex))


def main():
    data = load()

    def _audit(page, medium):
        result = page.evaluate(CHECK)
        print(medium, result, flush=True)
        if result["issues"]:
            raise RuntimeError(f"Figure layout check failed ({medium}): {result['issues']}")
        audit(result, *data)
        print(medium, "79 bars, 9 dots and all trace vertices verified", flush=True)

    render_figure(html_text=html(*data), stem=STEM, width=WIDTH, height=HEIGHT, audit_fn=_audit)


if __name__ == "__main__":
    main()
