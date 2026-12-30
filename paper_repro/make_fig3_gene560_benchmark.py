#!/usr/bin/env python3
"""Render the 560-target genetic benchmark as standalone SVG/HTML, PDF and PNG."""
from __future__ import annotations

from collections import Counter
import json
from math import log10
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from _render import DATA_PATH, render_figure
from make_fig1_architecture import (
    NAVY, TEAL, CORAL, SLATE, LINE, WHITE, MIST, rect, dot, path, label,
)

WIDTH, HEIGHT = 1440, 896
STEM = "fig3_gene560_benchmark"
PW = 696
DIRECT, BOOK, STATE, MLP, TX, PIE, RIDGE, CELL = MODELS = (
    "GPT-6.3-Astra (Direct)", "Static Textbook (N=240)", "Arc STATE-DEHead (Full)",
    "VCC-MLP (Full)", "TxPert-KG-GAT (Full)", "Arc PIE-PerceiverIO (Full)",
    "BioEmb-Ridge (Full)", "CellCodex",
)
NAMES = ("GPT-6.3-Astra\n(Direct)", "Static\nTextbook", "Arc STATE", "VCC-MLP",
         "TxPert", "Arc PIE", "BioEmb-\nRidge", "CellCodex")
SERIES = (
    (DIRECT, "Direct LLM", "#CBD5E1"), (STATE, "Arc STATE", "#94A3B8"),
    (TX, "TxPert", "#597998"), (PIE, "Arc PIE", "#95B9E2"),
    (RIDGE, "BioEmb-Ridge", SLATE), (CELL, "CellCodex", TEAL),
)
SUITES = {"test_hct116_160": "HCT116-Test", "ood_rpe1_200": "RPE1-OOD",
          "ood_jurkat_200": "Jurkat-OOD"}
QUADS = {"id_seen": "Seen–Seen", "id_unseen": "Unseen-Target",
         "ood_cl_seen": "Unseen-Line", "double_ood": "Dual-Unseen"}


def load():
    g = json.loads((DATA_PATH).read_text())["gene560"]
    rows = g["scale_rows"]
    assert len(rows) == len({(r["suite"], r["target"]) for r in rows}) == 560
    assert Counter(r["suite"] for r in rows) == dict(zip(SUITES, [160, 200, 200]))
    assert Counter(r["quad"] for r in rows) == dict(zip(QUADS, [60, 100, 200, 200]))
    for r in rows:
        for k in ("gt_len", "pie_len", "cellcodex_len"):
            assert type(r[k]) is int and r[k] >= 0
    return g


def panel(x, y, letter, title, note, body):
    return (f'<g id="{letter}" transform="translate({x} {y})" data-panel="{PW} 434">'
            + label(2, 30, letter, 31, NAVY, True)
            + label(37, 30, title, 23, NAVY, True)
            + label(PW-6, 29, note, 16, TEAL, True, "end")
            + rect(0, 48, PW, 36, MIST, r=8) + body + '</g>')


def center(x, y, value, size=16, color=SLATE, bold=False):
    return label(x, y, value, size, color, bold, "middle")


def vertical(x, y, value):
    return f'<g transform="translate({x} {y}) rotate(-90)">{center(0,0,value,16,NAVY,True)}</g>'


def key(x, color, text, bold=False):
    return (rect(x, 59, 14, 14, color, r=1.5)
            + label(x+21, 71.5, text, 15.5, TEAL if bold else SLATE, bold))


def grid(x, bottom, scale, ticks, name, annotations):
    s = vertical(17, bottom - ticks[-1]*scale/2, name)
    for tick in ticks:
        y = bottom - scale*tick
        start = x
        # Interrupt the rule around labels so it never runs through a digit.
        for cx, baseline in sorted(annotations):
            if baseline-17 <= y <= baseline+6:
                if cx-21 > start:
                    s += path(f"M{start} {y} H{cx-21}", "#E2E8F0", 1)
                start = cx+21
        if start < PW-4:
            s += path(f"M{start} {y} H{PW-4}", LINE if not tick else "#E2E8F0", 1.3 if not tick else 1)
        s += label(x-11, y+5, str(tick), 15, SLATE, False, "end")
    return s


def bar(x, base, w, scale, value, color):
    h = scale * value
    return (f'<rect data-value="{value}" x="{x-w/2}" y="{base-h}" '
            f'width="{w}" height="{h}" fill="{color}"/>')


def macro(g):
    mac = g["macro"]
    dark, light = "#617F9F", "#B4C9DF"
    s = key(18, dark, "Dir-F1") + key(121, light, "SpecF1")
    s += path("M236 66 H264", CORAL, 2.4) + dot(250,66,5,CORAL,WHITE,1.4)
    s += label(273, 71.5, "P@20", 15.5, CORAL, True)
    s += label(PW-15, 71.5, "Macro average across 3 suites", 15.5, SLATE, False, "end")
    x0, base, scale = 55, 373, 9.4
    xs = [x0 + (i+.5)*80 for i in range(8)]
    annotations = []
    # A separate linear strip shares the categorical x positions with the bars.
    points = [(x, 159 - (mac[k]["p20"]-18)*2.6) for x,k in zip(xs, MODELS)]
    s += path("M" + " L".join(f"{x} {y}" for x,y in points), CORAL, 2.4,
              extra='data-trace="precision"')
    for k, name, (x,y) in zip(MODELS, NAMES, points):
        cc = k == CELL
        s += dot(x, y, 6.5 if cc else 5, CORAL, WHITE, 1.6)
        s += center(x, y-12, f'{mac[k]["p20"]:.1f}%', 17 if cc else 15, CORAL, cc)
        for j, field in enumerate(("dir_f1", "spec_f1")):
            value = mac[k][field]
            bx = x + (14 if j else -14)
            color = (TEAL, "#80C4B9")[j] if cc else (dark, light)[j]
            s += bar(bx, base, 24, scale, value, color)
            if cc or not j:
                annotations.append((bx, base-scale*value-8))
                s += center(bx, base-scale*value-8, f"{value:.1f}",
                            16 if cc else 15, TEAL if cc else SLATE, cc)
        for line, part in enumerate(name.split("\n")):
            s += center(x-3 if k == DIRECT else x, base+25+line*19, part, 14.5, TEAL if cc else NAVY, cc)
    s = grid(x0, base, scale, [0, 5, 10, 15, 20], "F1 score", annotations) + s
    return panel(8, 6, "a", "Genetic Perturbation Performance", "560 targets", s)


def grouped(g, suite):
    s = "".join(key(x, color, name, k == CELL)
                for x, (k, name, color) in zip([12, 132, 253, 343, 440, 582], SERIES))
    groups, field = (SUITES, "suite") if suite else (QUADS, "quad")
    counts = Counter(r[field] for r in g["scale_rows"])
    ticks = [0,5,10,15,20,25] if suite else [0,4,8,12,16]
    base, scale = 373, (260 if suite else 250)/ticks[-1]
    annotations = []
    span = 636 / len(groups)
    pitch = 28 if suite else 21
    for i, (group, title) in enumerate(groups.items()):
        cx = 56 + span*(i+.5)
        for j, (model, _, color) in enumerate(SERIES):
            val = (g["per_suite"][group][model]["all"]["dir_f1"] if suite
                   else g["quadrants"][model][group]["sf"])
            x = cx + pitch*(j-2.5)
            s += bar(x, base, pitch-3.5, scale, val, color)
            if model == CELL:
                annotations.append((x+4, base-val*scale-9))
                s += center(x+4, base-val*scale-9, f"{val:.1f}", 16.5, TEAL, True)
        unseen = "unseen, " if suite and "ood" in group else ""
        s += center(cx, base+25, title, 16.5, NAVY, True)
        s += center(cx, base+46, f"({unseen}n={counts[group]})", 15.5)
    s = grid(56, base, scale, ticks, "Dir-F1" if suite else "SpecF1", annotations) + s
    if suite:
        return panel(736, 6, "b", "Directional F1 by Test Suite", "2 unseen cell lines", s)
    return panel(8, 460, "c", "Perturbation Specificity", "4 generalization quadrants", s)


def calibration(g):
    rows, mac = g["scale_rows"], g["macro"]
    cc = [r["cellcodex_len"] for r in rows]
    cap = max(r["pie_len"] for r in rows)
    blue = "#6488EA"
    s = dot(21,66,5.5,"#9CB4F1") + label(35,71.5,f"Arc PIE ({min(r['pie_len'] for r in rows):,}–{cap:,} DEGs)",15.5)
    s += dot(238,66,5.5,TEAL) + label(252,71.5,f"CellCodex ({min(cc):,}–{max(cc):,} DEGs)",15.5,TEAL,True)
    s += path("M505 66 H542", NAVY, 1.8, extra='stroke-dasharray="6 5"')
    s += label(552,71.5,"Identity (y = x)",15.5)
    left, right, top, bottom, limit = 81, 690, 105, 373, 3.55

    def x(n):
        return left + (right-left)*log10(1+n)/limit

    def y(n):
        return bottom - (bottom-top)*log10(1+n)/limit

    for n in (0, 10, 100, 1000):
        color = LINE if n == 0 else "#E2E8F0"
        start = 329 if n == 1000 else bottom
        s += path(f"M{left} {y(n)} H{right} M{x(n)} {start} V{top}",color,1.1)
        s += center(x(n),bottom+23,f"{n:,}",15)
        s += label(left-11,y(n)+5,f"{n:,}",15,SLATE,False,"end")
    s += vertical(18,(top+bottom)/2,"Predicted DEG count")
    s += center((left+right)/2, bottom+49, "Observed DEG count", 16, NAVY, True)
    s += label(left+10,top+23,f"Decoding bound ({cap:,})",14,SLATE,False)
    s += path(f"M{left+10} {y(cap)} H{x(10)-6}", "#849ED5", 1.3)
    s += path(f"M{left} {bottom} L{right} {top}", NAVY, 1.75, extra='stroke-dasharray="6 5"')
    for name, field, color, radius, alpha in (
        ("Arc PIE", "pie_len", blue, 3.55, .39), ("CellCodex", "cellcodex_len", TEAL, 3.05, .73)
    ):
        s += f'<g data-model="{name}" fill="{color}" fill-opacity="{alpha}">'
        for r in rows:
            obs, pred = r["gt_len"], r[field]
            assert max(log10(1+obs), log10(1+pred)) < limit
            s += (f'<circle cx="{x(obs)}" cy="{y(pred)}" r="{radius}" '
                  f'data-observed="{obs}" data-predicted="{pred}"/>\n')
        s += '</g>'
    s += '<g id="summary">' + rect(496,333,194,39,"#E5F4F0",r=9)
    s += label(502,357.5,"Size-Corr",13.5,NAVY,True)
    for y0, model, name, color in [(349,CELL,"CellCodex",TEAL),(367,PIE,"Arc PIE",SLATE)]:
        s += label(573,y0,name,14,color,model==CELL)
        s += label(684,y0,f'{mac[model]["scale_sp"]:.3f}',14,color,True,"end")
    s += '</g>'
    return panel(736,460,"d","Response-Size Calibration",f"{len(rows)} perturbations",s)


def html(g):
    body = "\n".join([macro(g), grouped(g,True), grouped(g,False), calibration(g)])
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>CellCodex | Genetic perturbation benchmark</title>
<style>
@page {{size:{WIDTH}px {HEIGHT}px; margin:0}}
html,body,svg {{width:{WIDTH}px;height:{HEIGHT}px;margin:0;display:block;background:white}}
svg {{font-family:'Liberation Sans',Arial,sans-serif;stroke-linecap:round;stroke-linejoin:round;
     text-rendering:geometricPrecision;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
text {{white-space:pre}}
</style>
<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
aria-label="Performance and response calibration across 560 genetic perturbations.
Both DEG count axes use log10(1 + count) with ticks in original units.">
{body}
</svg></body></html>"""


CHECK = """() => {
  const issues = [], svg = document.querySelector('svg');
  const bounds = n => n.getBoundingClientRect();
  const overlap = (a,b,p=1) => a.left < b.right+p && a.right+p > b.left &&
                                a.top < b.bottom+p && a.bottom+p > b.top;
  const inside = (a,b,p=0) => a.left-p>=b.left && a.top-p>=b.top &&
                               a.right+p<=b.right && a.bottom+p<=b.bottom;
  const name = n => n.textContent || n.outerHTML.slice(0,75);
  for(const panel of svg.querySelectorAll('[data-panel]')) {
    const {e,f} = panel.getScreenCTM();
    const box = new DOMRect(e,f,...panel.dataset.panel.split(' ').map(Number));
    if(!inside(box,bounds(svg))) issues.push(['panel clipped',panel.id]);
    const labels = [...panel.querySelectorAll('text')];
    const marks = [...panel.querySelectorAll('circle,rect:not([width="696"]):not(#summary rect)')];
    const bars = [...panel.querySelectorAll('[data-value]')];
    const summary = panel.querySelector('#summary');
    for(const n of panel.querySelectorAll('rect,circle,text,path')) {
      const style = getComputedStyle(n);
      const pad = style.stroke==='none' ? 0 : parseFloat(style.strokeWidth)/2;
      if(!inside(bounds(n),box,pad)) issues.push([panel.id,'clipped',name(n)]);
    }
    for (const [i,el] of labels.entries()) {
      const b = bounds(el);
      for(const n of [...labels.slice(i+1), ...marks])
        if(overlap(b,bounds(n))) issues.push([panel.id,name(el),name(n)]);
      if(el.closest('#summary') && !inside(b,bounds(summary.querySelector('rect'))))
        issues.push(['summary clipped',name(el)]);
    }
    for(const [i,el] of bars.entries())
      for(const other of bars.slice(i+1))
        if(overlap(bounds(el),bounds(other))) issues.push(['bars',name(el),name(other)]);
    if(summary) for(const mark of marks)
      if(overlap(bounds(summary),bounds(mark))) issues.push(['summary',name(mark)]);
    for (const line of panel.querySelectorAll('path')) {
      const matrix = line.getScreenCTM(), boxes = labels.map(bounds);
      for(let i=0;i<=line.getTotalLength();i+=1) {
        const p = line.getPointAtLength(i).matrixTransform(matrix);
        const j = boxes.findIndex(b=>p.x>=b.left-1 && p.x<=b.right+1 &&
                                   p.y>=b.top-1 && p.y<=b.bottom+1);
        if(j>=0) {issues.push([panel.id,name(line),name(labels[j])]);break}
      }
    }
  }
  return {labels:svg.querySelectorAll('text').length, bars:svg.querySelectorAll('[data-value]').length,
          points:svg.querySelectorAll('[data-model] circle').length, issues};
}"""


def main():
    g = load()

    def _audit(page, medium):
        result = page.evaluate(CHECK)
        print(medium, result)
        if result["issues"] or result["points"] != 1120 or result["bars"] != 58:
            raise RuntimeError(f"Figure layout check failed ({medium}): {result}")

    render_figure(html_text=html(g), stem=STEM, width=WIDTH, height=HEIGHT, audit_fn=_audit)


if __name__ == "__main__":
    main()
