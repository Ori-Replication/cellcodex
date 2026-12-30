#!/usr/bin/env python3
"""Draw the genetic and chemical benchmark splits and audit the exported figure."""
from __future__ import annotations

from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from _render import DATA_PATH, render_figure
from make_fig1_architecture import (
    NAVY, TEAL, WHITE, SLATE, MIST, LINE, PALE, rect, path, label,
)

WIDTH, HEIGHT = 1440, 664
STEM = "fig2_benchmark_splits"
COLORS = {"train": NAVY, "val": "#C67D3B", "test": TEAL}
GENE = ("HCT116", "HEK293T", "K562", "HepG2", "RPE1", "Jurkat")
DRUG = ("A-172", "A498", "BT-474", "HCT15", "HepG2/C3A", "LOX-IMVI",
        "PANC-1", "SW480", "A549", "HT-29")
QUADS = ("id_seen", "ood_cl_seen", "id_unseen", "double_ood")
BASE, LEFT = 438, 76


def load():
    data = json.loads((DATA_PATH).read_text())
    panels = []
    for track, lines, result in [("gene", GENE, "gene560"), ("drug", DRUG, "drug400")]:
        split = data["splits"][track]
        train = split["train_by_cl"]
        assert set(train) == set(lines[:-2])
        rows = data[result]["scale_rows"]
        assert set(r["suite"] for r in rows) == set(split["test_by_suite"])
        for suite, spec in split["test_by_suite"].items():
            batch = [r for r in rows if r["suite"] == suite]
            assert len(batch) == spec["total"]
            assert Counter(r["quad"] for r in batch) == spec["quadrants"]
            expected = spec["by_cl"] if "by_cl" in spec else {spec["cell_line"]: len(batch)}
            assert Counter(r["cl"] for r in batch) == expected

        # The JSON only stores validation totals. Use the allocation in make_splits().
        bars = Counter({(cl, "train", 1): n for cl, n in train.items()})
        if track == "gene":
            bars["HCT116", "val", 1] = 40
            bars["HCT116", "val", -1] = 80
        else:
            for cl in train:
                bars[cl, "val", 1] = 24
        for row in rows:
            cl, q = row["cl"], row["quad"]
            assert cl in lines and (cl in train) == (q in QUADS[::2])
            bars[cl, "test", 1 if q in QUADS[:2] else -1] += 1
        totals = tuple(sum(n for (_, k, _), n in bars.items() if k == key) for key in COLORS)
        assert totals == tuple(split[key + "_total"] for key in COLORS)
        quads = Counter(r["quad"] for r in rows)
        panels.append((lines, bars, totals, [quads[q] for q in QUADS]))
    return panels


def center(x, y, text, size=16, color=SLATE, bold=False):
    return label(x, y, text, size, color, bold, "middle")


def segment(cl, key, sign, x, y, w, h, count):
    size = 14 if h < 20 else 15.5
    return (f'<g data-cl="{cl}" data-kind="{key}" data-sign="{sign}">'
            f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" fill="{COLORS[key]}"/>'
            + center(x, y+h/2+size*.35, str(count), size, WHITE, True) + '</g>')


def panel(lines, bars, totals, counts):
    genetic = lines == GENE
    if genetic:
        letter, title, origin = "a", "Genetic Perturbations · CRISPRi", 8
        slots, bar_width, step, noun = [92]*6, 54, 200, "targets"
    else:
        letter, title, origin = "b", "Chemical Perturbations · Tahoe-100M", 664
        # Wider slots for HepG2/C3A and LOX-IMVI keep all ten names horizontal.
        slots, bar_width, step, noun = [60, 56, 62, 62, 91, 76, 65, 60, 78, 78], 41, 50, "drugs"
    right = LEFT + sum(slots)
    divide = right - sum(slots[-2:])
    scale = 304 / (800 if genetic else 250)
    ntrain, nval, ntest = totals
    s = [f'<g id="{letter}" transform="translate({origin} 0)" data-width="{right+4}">',
         label(2, 36, letter, 31, NAVY, True),
         label(37, 36, title, 23, NAVY, True),
         label(right-2, 35, f"{ntest} held-out test", 16, TEAL, True, "end"),
         rect(0, 54, divide, 36, MIST, r=8),
         rect(divide, 54, right-divide, 502, "#FDF6F4", r=0),
         path(f"M{divide} 55 V555", "#94A3B8", 1.4, extra='stroke-dasharray="5 5"'),
         '<g transform="translate(18 324) rotate(-90)">'
         + center(0, 0, f"Perturbations (+ seen {noun} / − unseen {noun})", 16, NAVY, True)
         + '</g>']
    for j, (x, name) in enumerate([((LEFT+divide)/2, "Training cell lines"),
                                   ((divide+right)/2, "Unseen cell lines")]):
        s.append(center(x, 77.5, name, 16, NAVY, True))
        for i in (j, j+2):
            quad = ("Seen–Seen", "Unseen-Line", "Unseen-Target", "Dual-Unseen")[i]
            text = f"{quad} ({counts[i]})" if counts[i] else "Training + validation"
            s.append(center(x, 117 if i < 2 else 545, text, 15.5,
                            TEAL if counts[i] else SLATE, True))

    for tick in range(-step, (800 if genetic else 250)+1, step):
        y = BASE - tick*scale
        if tick:
            s.append(path(f"M{LEFT} {y} H{right}", "#E2E8F0", 1))
        s.append(label(LEFT-10, y+5, str(tick).replace("-", "−"), 15, SLATE, False, "end"))

    left = LEFT
    for cl, slot in zip(lines, slots):
        x = left + slot/2
        left += slot
        s.append(center(x, 578, cl, 15, NAVY))
        for sign in (1, -1):
            offset = 0
            for key in COLORS:
                n = bars[cl, key, sign]
                if n:
                    y = BASE - scale*(offset+n if sign > 0 else -offset)
                    s.append(segment(cl, key, sign, x, y, bar_width, n*scale, n))
                    offset += n
    s.append(path(f"M{LEFT} {BASE} H{right}", LINE, 1.5))
    s.append(center((right+4)/2, 610,
                    f"**{ntrain:,}** train · **{nval}** validation · **{ntest}** held-out test",
                    17, NAVY))
    return "\n".join(s) + '</g>'


def html(panels):
    body = "\n".join(panel(*data) for data in panels)
    total = sum(p[2][-1] for p in panels)
    legend = rect(8, 626, WIDTH-16, 36, PALE, r=8)
    for x, (key, color), text in zip((402, 552, 838), COLORS.items(),
            ("Training", "Validation (baseline tuning)", f"Held-out test ({total} total)")):
        legend += rect(x, 637, 14, 14, color, r=1.5)
        legend += label(x+22, 649.5, text, 16, TEAL if key == "test" else SLATE, key == "test")
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>CellCodex | Benchmark splits</title>
<style>
@page {{size:{WIDTH}px {HEIGHT}px; margin:0}}
html,body,svg {{width:{WIDTH}px;height:{HEIGHT}px;margin:0;display:block;background:white}}
svg {{font-family:'Liberation Sans',Arial,sans-serif;stroke-linecap:round;stroke-linejoin:round;
     text-rendering:geometricPrecision;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
text {{white-space:pre}}
</style>
<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
aria-label="Benchmark splits by cell line. Counts above zero indicate seen targets or drugs.
Counts below zero indicate unseen targets or drugs. Parentheses give held-out quadrant counts.">
{body}
<g id="legend">{legend}</g>
</svg></body></html>"""


# Inspect actual SVG geometry, including transformed axis titles. Grid rules are
# behind the bars. Use glyph ink bounds for labels inside the smallest segments.
CHECK = """() => {
  const svg = document.querySelector('svg'), issues = [], bars = [];
  const box = n => n.getBoundingClientRect();
  const inside = (a,b,p=0) => a.left>=b.left+p && a.top>=b.top+p &&
                              a.right<=b.right-p && a.bottom<=b.bottom-p;
  const hit = (a,b,p=1) => a.left<b.right+p && b.left<a.right+p &&
                           a.top<b.bottom+p && b.top<a.bottom+p;
  const name = n => n.textContent || n.outerHTML.slice(0,85);
  const all = sel => [...svg.querySelectorAll(sel)];
  const labels = all("text"), marks = all("[data-cl] rect,#legend rect[width='14']");
  const ctx = document.createElement("canvas").getContext("2d");
  for(const node of all("rect,path,text")) {
    const group = node.closest('[data-width]');
    const boundary = group ? new DOMRect(group.getScreenCTM().e,0,+group.dataset.width,622) : box(svg);
    const style = getComputedStyle(node);
    const inset = style.stroke === 'none' ? 0 : parseFloat(style.strokeWidth)/2;
    if(!inside(box(node),boundary,inset) || !inside(box(node),box(svg),inset))
      issues.push(['clip',name(node)]);
  }
  for(const [i,t] of labels.entries()) {
    const b = box(t), group = t.closest('[data-cl]');
    for(const other of labels.slice(i+1))
      if(hit(b,box(other))) issues.push(['text',name(t),name(other)]);
    if(group) {
      const r = group.querySelector('rect'), rb = box(r), style = getComputedStyle(t);
      ctx.font = style.fontWeight+' '+style.fontSize+' '+style.fontFamily;
      const m = ctx.measureText(name(t)), y = t.getScreenCTM().f + +t.getAttribute('y');
      const ink = new DOMRect(b.left,y-m.actualBoundingBoxAscent,b.width,
                             m.actualBoundingBoxAscent+m.actualBoundingBoxDescent);
      if(!inside(ink,rb,1)) issues.push(['ink',name(t),ink.toJSON(),rb.toJSON()]);
      const p = group.closest('[data-width]');
      const tick = s => [...p.querySelectorAll(':scope > text')].find(n=>name(n)===s);
      const zero = box(tick('0')), top = box(tick(p.id==='a'?'800':'250'));
      for(const node of [tick(group.dataset.cl),t]) {
        const x = node.getScreenCTM().e + node.x.baseVal[0].value;
        if(node.getAttribute('text-anchor')!=='middle' || Math.abs(x-rb.left-rb.width/2)>.01)
          issues.push(['column',name(node),x,rb.left+rb.width/2]);
      }
      bars.push([p.id,group.dataset.cl,group.dataset.kind,+group.dataset.sign,name(t),
                 rb.top,rb.bottom,zero.top-top.top,r.getAttribute('fill')]);
    }
    for(const mark of marks)
      if(mark.parentElement!==group && hit(b,box(mark),group?-1:1))
        issues.push(['mark',name(t),name(mark)]);
    for(const rule of all("path"))
      if((!group || rule.hasAttribute("stroke-dasharray")) && hit(b,box(rule),1))
        issues.push(['rule',name(t),name(rule)]);
  }
  for(const [i,r] of marks.entries())
    for(const other of marks.slice(i+1))
      if(hit(box(r),box(other),-.01)) issues.push(['bars',name(r),name(other)]);
  return {issues,bars,labels:labels.map(name)};
}"""


def audit(page, medium, panels):
    result = page.evaluate(CHECK)
    if result["issues"]:
        page.screenshot(path="/tmp/cell_fig2_debug.png")
        raise ValueError(result["issues"])
    labels = result["labels"]
    for letter, (lines, counts, totals, quads) in zip("ab", panels):
        # Independent regression values in (train+, val+, test+, val-, test-) order.
        if letter == "a":
            reference = [(315,40,60,80,100), (228,0,0,0,0), (781,0,0,0,0),
                         (525,0,0,0,0), (0,0,100,0,100), (0,0,100,0,100)]
            assert quads == [60, 200, 100, 200]
        else:
            reference = [(218,24,0,0,25)]*8 + [(0,0,51,0,50), (0,0,49,0,50)]
            assert quads == [0, 100, 200, 100]
        assert f"{totals[0]:,} train · {totals[1]} validation · {totals[2]} held-out test" in labels
        assert f"{totals[2]} held-out test" in labels
        for name, n in zip(("Seen–Seen","Unseen-Line","Unseen-Target","Dual-Unseen"), quads):
            if n:
                assert f"{name} ({n})" in labels
        rows = [r for r in result["bars"] if r[0] == letter]
        assert len(rows) == len(counts) == sum(bool(n) for row in reference for n in row)
        actual = {(cl,k,s): rest for _,cl,k,s,*rest in rows}
        for cl, expected in zip(lines, reference):
            offsets = {1: 0, -1: 0}
            keys = (("train",1), ("val",1), ("test",1), ("val",-1), ("test",-1))
            for (key, sign), n in zip(keys, expected):
                assert counts[cl,key,sign] == n
                if not n:
                    continue
                text, top, bottom, span, fill = actual.pop((cl,key,sign))
                scale = span / (800 if letter == "a" else 250)
                assert text == str(n) and fill == COLORS[key]
                assert abs((bottom-top)/scale-n) < .01, (cl, top, bottom, n)
                edge = bottom if sign == 1 else top
                assert abs(edge - (BASE-sign*offsets[sign]*scale)) < .01
                offsets[sign] += n
        assert not actual
    assert "Held-out test (960 total)" in labels
    print(medium, len(labels), "labels,", len(result["bars"]), "verified segments, no collisions or clipping")


def main():
    panels = load()

    def _audit(page, medium):
        audit(page, medium, panels)

    render_figure(html_text=html(panels), stem=STEM, width=WIDTH, height=HEIGHT, audit_fn=_audit)


if __name__ == "__main__":
    main()
