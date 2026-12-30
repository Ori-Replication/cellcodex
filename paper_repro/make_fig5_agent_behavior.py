#!/usr/bin/env python3
"""Build and check the three-panel retrieval and prompting figure offline."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from _render import DATA_PATH, render_figure
from make_fig1_architecture import (
    NAVY, TEAL, SLATE, LINE, WHITE, MIST, label, path, rect,
)

STEM = "fig5_agent_behavior_and_evolution"
WIDTH, HEIGHT = 1536, 616
OCHRE = "#C67D3B"
GRID = "#E2E8F0"
DASH = 'stroke-dasharray="5 5"'
PANELS = {"a": (8, 470), "b": (506, 490), "c": (1024, 504)}
BENCH = {"gene": "gene560", "drug": "drug400"}
QUADS = (("id_seen", "Seen–Seen"), ("id_unseen", "Unseen-T"),
         ("ood_cl_seen", "Unseen-CL"), ("double_ood", "Dual-OOD"))
LAYERS = (
    ("read_handbook_sections", "Read handbook", OCHRE),
    ("query_similar_experiments", "Similar screens", TEAL),
    ("query_individual_experiments", "Individual screens", "#80C4B9"),
    ("query_backdrop", "Training backdrop", "#7699BE"),
    ("search_handbook", "Search handbook", NAVY),
)
ROWS = {
    "gene": (("RPE1", "(p53+ epi.)"), ("Jurkat", "(T-cell susp.)")),
    "drug": (("A549", "(KRAS lung)"), ("HT-29", "(BRAF colon)")),
}
COLS = {"gene": ("HCT116", "HEK293T", "HepG2", "K562"),
        "drug": ("A-172", "A498", "BT-474", "HCT15", "HepG2/C3A", "LOX-IMVI", "PANC-1", "SW480")}
METRICS = (("dir_f1", "Dir-F1"), ("spec_f1", "SpecF1"), ("unseen_spec", "Unseen SpecF1"))
SERIES = (("GPT-6.3-Astra (Direct)", LINE, SLATE), ("Static Textbook", OCHRE, "#995422"),
          ("CellCodex", TEAL, TEAL))


def models(data, kind):
    scores = data[BENCH[kind]]["macro"]
    # The genetic and chemical experiments have different static reference sizes.
    book = "Static Textbook (N=240)" if kind == "gene" else "Static Textbook (N=160)"
    cell = "CellCodex"
    return [scores[k] for k in ("GPT-6.3-Astra (Direct)", book, cell)]


def center(x, y, text, size=16, color=SLATE, bold=False):
    return label(x, y, text, size, color, bold, "middle")


def tilted(x, y, text, angle):
    return (f'<g transform="translate({x} {y}) rotate({angle})">'
            + label(0, 0, text, 15, NAVY, False, "end") + "</g>")


def panel(letter, title, caption, note, content):
    x, w = PANELS[letter]
    return (f'<g id="{letter}" transform="translate({x} 0)" data-width="{w}">\n'
            + label(2, 34, letter, 31, NAVY, True)
            + label(37, 34, title, 23, NAVY, True)
            + label(3, 65, caption, 16, SLATE)
            + label(w-5, 65, note, 16, TEAL, True, "end")
            + '<g class="strip">' + rect(0, 80, w, 52, MIST, r=8) + '</g>\n'
            + content + '</g>')


def mark(x, y, w, h, color, value, radius=0):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{color}" data-value="{value}"/>')


def retrieval(telemetry, n):
    s = ""
    for x, (_, name, color) in zip((10, 104, 189, 282, 377), LAYERS):
        first, second = name.split()
        s += rect(x, 99, 14, 14, color, r=1.5)
        s += label(x+19, 102, first, 15) + label(x+19, 120, second, 15)
    groups = [(kind, q, ("G: " if kind == "gene" else "D: ") + name)
              for kind in BENCH for q, name in QUADS if q in telemetry[kind]["by_quadrant"]]
    base, scale = 530, 67
    xs = [75 + 59*i + (8 if i>=4 else 0) for i in range(len(groups))]
    for tick in range(6):
        y = base - tick*scale
        s += label(24, y+5, str(tick), 15, SLATE, False, "end")
        start = 35
        for x, (kind, q, _) in zip(xs, groups):
            total = telemetry[kind]["by_quadrant"][q]["total_tools_per_q"]
            if abs(y - (base-scale*total-17)) < 13:
                s += path(f"M{start} {y} H{x-22}", GRID, 1)
                start = x+22
        s += path(f"M{start} {y} H468", GRID if tick else LINE, 1 if tick else 1.3)
    s += path("M285.5 151 V530", "#94A3B8", 1.4, extra=DASH)
    for x, (kind, q, name) in zip(xs, groups):
        info = telemetry[kind]["by_quadrant"][q]
        s += f'<g class="stack" data-id="{kind}/{q}">'
        y = base
        for key, _, color in LAYERS:
            value = info[key]
            h = scale*value
            y -= h
            s += mark(x-20, y, 40, h, color, value)
        # Report the separately tabulated total. Layer means are rounded to 3 decimals.
        s += center(x, y-11, f'{info["total_tools_per_q"]:.2f}', 17, NAVY, True)
        s += tilted(x+21, base+22, name, -32) + '</g>\n'
    return panel("a", "Retrieval Tool Usage Across Quadrants",
                 "Mean tool calls per query", f"{n} queries", s)


def ramp(pct):
    stops = [(0, MIST), (2, "#D7EEEA"), (20, "#94D1C4"), (45, TEAL), (100, NAVY)]
    for (lo, a), (hi, b) in zip(stops, stops[1:]):
        if lo <= pct <= hi:
            t = (pct-lo)/(hi-lo)
            rgb = [round(int(a[j:j+2],16)*(1-t) + int(b[j:j+2],16)*t) for j in (1,3,5)]
            return "#" + bytes(rgb).hex().upper()
    raise ValueError(pct)


def luminance(color):
    def linear(channel):
        v = channel/255
        return v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
    return sum(k*linear(c) for k,c in zip((.2126,.7152,.0722),bytes.fromhex(color[1:])))


def percentage(p):
    # Keep half-percent increments in the two 200-query rows.
    return f"{p:g}%" if p % 1 == .5 else f"{p:.0f}%"


def selection(telemetry):
    s = ""
    for kind, title, top in (("gene","Genetic",80), ("drug","Chemical",328)):
        t = telemetry[kind]
        if kind == "drug":
            s += '<g class="strip">' + rect(0, top, 490, 52, MIST, r=8) + "</g>"
        s += center(245, top+32, f"{title} · Unseen cell lines (% consulting CL)", 17, NAVY, True)
        pitch = 376/len(COLS[kind])
        for i, (row, desc) in enumerate(ROWS[kind]):
            y = top + 68 + 67*i
            s += label(101, y+28, row, 17, NAVY, True, "end")
            s += label(101, y+48, desc, 14.5, SLATE, False, "end")
            counts = t["unseen_cl_analog_combined"][row]
            for j, col in enumerate(COLS[kind]):
                key = "cl_" + re.sub(r"[-/]", "_", col.lower())
                value = 100*counts.get(key, 0)/t["unseen_cl_totals"][row]
                fill = ramp(value)
                ink = WHITE if luminance(fill) < .18 else NAVY
                x = 112 + j*pitch
                s += f'<g class="cell" data-id="{row}/{col}">'
                s += mark(x, y, pitch-3, 64, fill, value, 3)
                s += center(x+(pitch-3)/2, y+6+32, percentage(value),
                            18 if kind == "gene" else 16, ink, True) + '</g>\n'
        for j, col in enumerate(COLS[kind]):
            x = 110.5 + (j+.5)*pitch
            s += (center(x, 306, col, 15.5, NAVY) if kind == "gene"
                  else tilted(x+11, 552, col, -32))
    return panel("b", "Homologous Training Cell-Line Selection",
                 "Handbook sections or backdrops", "Unseen cell lines", s)


def comparison(data, n):
    s = ""
    for j, (name, color, ink) in enumerate(SERIES):
        x = (18, 213, 370)[j]
        s += rect(x, 99, 14, 14, color, r=1.5)
        s += label(x+21, 111.5, name, 15.5, ink if j==2 else SLATE, j==2)
    left, scale = 119, 11.8
    annotations = []
    bars = ""
    for kind, title, y0, mid in (("gene","Genetic",151,254), ("drug","Chemical",389,455)):
        size = data["agent_telemetry"][kind]["n_completed"]
        s += (f'<g transform="translate(18 {mid}) rotate(-90)">'
              + center(0, 0, f"{title} ({size})", 16.5, NAVY, True) + '</g>')
        for i, (field, name) in enumerate(METRICS[:3 if kind=="gene" else 2]):
            y = y0 + 74*i
            lines = name.split()
            for k, part in enumerate(lines):
                s += label(left-12, y+35+19*(k-(len(lines)-1)/2), part, 16, NAVY, False, "end")
            for j, (scores, (_, color, ink)) in enumerate(zip(models(data,kind), SERIES)):
                v = scores[field]
                cy = y + 9 + 21*j
                end = left + scale*v
                bars += f'<g class="score" data-id="{kind}/{field}/{j}">'
                bars += mark(left, cy-8.5, scale*v, 17, color, v)
                bars += label(end+7, cy+5.5, f"{v:.1f}", 16, ink, j==2) + '</g>\n'
                annotations.append((cy, end+7))
    # Interrupt gridlines at number labels so that no rule runs through type.
    for tick in range(0,31,5):
        x = left + tick*scale
        start = 147
        for cy, tx in annotations:
            if tx-3 <= x <= tx+36:
                if cy-11 > start:
                    s += path(f"M{x} {start} V{cy-11}", GRID, 1)
                start = cy+11
        if start < 530:
            s += path(f"M{x} {start} V530", GRID if tick else LINE, 1 if tick else 1.3)
        s += center(x, 556, str(tick), 15)
    s += path("M4 373 H499", "#94A3B8", 1.4, extra=DASH)
    s += path(f"M{left} 530 H473", LINE, 1.3) + center(296, 590, "F1 score", 16, NAVY, True)
    return panel("c", "Gain Over Direct GPT-6.3-Astra Prompting",
                 "Macro-averaged F1 scores", f"Frozen backbone · N={n}", s+bars)


def html(data):
    t = data["agent_telemetry"]
    n = sum(t[k]["n_completed"] for k in BENCH)
    content = "\n".join((retrieval(t,n), selection(t), comparison(data,n)))
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>CellCodex | Retrieval and prompting</title>
<style>
@page {{size:{WIDTH}px {HEIGHT}px; margin:0}}
html,body,svg {{width:{WIDTH}px;height:{HEIGHT}px;margin:0;display:block;background:white}}
svg {{font-family:'Liberation Sans',Arial,sans-serif;stroke-linecap:round;stroke-linejoin:round;
     text-rendering:geometricPrecision;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
text {{white-space:pre}}
</style>
<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
aria-label="Retrieval tool calls, training cell lines consulted and macro F1 scores across {n} perturbations.">
{content}
</svg></body></html>"""


# Use transformed SVG bounding boxes. Axis-aligned envelopes alone would flag
# perfectly separated oblique tick labels. Test the actual four corners instead.
CHECK = """() => {
  const svg = document.querySelector("svg"), issues = [], marks = [];
  const name = n => n.textContent || n.outerHTML.slice(0,95);
  const corners = n => {
    const m = n.getScreenCTM(), {x,y,width:w,height:h} = n.getBBox();
    const st = getComputedStyle(n), r = st.stroke==='none' ? 0 : parseFloat(st.strokeWidth)/2;
    return [[x-r,y-r],[x+w+r,y-r],[x+w+r,y+h+r],[x-r,y+h+r]]
      .map(([u,v])=>new DOMPoint(u,v).matrixTransform(m));
  };
  function overlap(a,b,pad) {
    for(const box of [a,b]) for(let i=0;i<2;i++){
      const dx = box[i+1].x-box[i].x, dy = box[i+1].y-box[i].y;
      const project = poly=>poly.map(p=>(p.x*dx+p.y*dy)/Math.hypot(dx,dy));
      const u=project(a), v=project(b);
      if(Math.max(...u)+pad<=Math.min(...v)||Math.max(...v)+pad<=Math.min(...u))
        return false;
    }
    return true;
  }
  const inside = (a,b,p=0)=>a.left>=b.left+p && a.right<=b.right-p &&
                             a.top>=b.top+p && a.bottom<=b.bottom-p;
  const panels = [];
  for(const g of svg.querySelectorAll('[data-width]')){
    const {e,f} = g.getScreenCTM(), panel = new DOMRect(e,f,+g.dataset.width,svg.clientHeight);
    if(!inside(panel,svg.getBoundingClientRect()) || panels.some(p=>p.right>panel.left))
      issues.push(['panel bounds',g.id]);
    panels.push(panel);
    const all=[...g.querySelectorAll('rect,text,path')];
    const boxes=new Map(all.map(n=>[n,corners(n)]));
    for(const [i,n] of all.entries()){
      const b=n.getBoundingClientRect();
      if(!inside(b,panel) || boxes.get(n).some(p=>p.x<panel.left||p.x>panel.right||
         p.y<panel.top||p.y>panel.bottom)) issues.push(['clipped',g.id,name(n)]);
      if(n.hasAttribute('data-value')){
        const parent=n.parentNode;
        marks.push({id:parent.dataset.id,value:+n.dataset.value,color:n.getAttribute('fill'),
          labels:[...parent.querySelectorAll('text')].map(t=>t.textContent),
          ink:parent.querySelector('text').getAttribute('fill'),
          x:b.x-e,y:b.y-f,w:b.width,h:b.height});
      }
      for(const other of all.slice(i+1)){
        const pair=[n,other];
        // White-space rules run behind bars. Only label/rule conflicts are errors.
        if(pair.some(a=>a.matches('path')) && !pair.some(a=>a.matches('text'))) continue;
        const strip=pair.find(a=>a.closest('.strip'));
        if(strip){
          const a=strip===n?other:n;
          if(overlap(boxes.get(strip),boxes.get(a),1) &&
             !inside(a.getBoundingClientRect(),strip.getBoundingClientRect(),2))
            issues.push(['strip',name(a)]);
          continue;
        }
        if(n.closest('.cell') && other.parentNode===n.parentNode){
          if(!inside(other.getBoundingClientRect(),b,2)) issues.push(['cell',name(other)]);
          continue;
        }
        const pad=n.matches('.stack rect') && n.parentNode===other.parentNode &&
                  other.matches('rect') ? -0.001 : 1;
        if(overlap(boxes.get(n),boxes.get(other),pad))
          issues.push(['overlap',g.id,name(n),name(other)]);
      }
    }
  }
  return {issues,marks,labels:svg.querySelectorAll('text').length};
}"""


def verify_data(dom, data):
    """Test actual DOM geometry in CSS pixels and displayed values against the source."""
    t = data["agent_telemetry"]
    marks = {}
    for mark_data in dom["marks"]:
        marks.setdefault(mark_data["id"], []).append(mark_data)

    def verify(m, v, fill, x, y, w, h):
        assert m["value"] == v and m["color"] == fill, (m,v,fill)
        for key, expected in zip(("x","y","w","h"), (x,y,w,h)):
            assert abs(m[key]-expected) < .001, (m,key,expected)

    index = 0
    for kind, count in (("gene",560), ("drug",400)):
        info = t[kind]
        quads = info["by_quadrant"]
        assert sum(q["n"] for q in quads.values()) == info["n_completed"] == count
        assert len(data[BENCH[kind]]["scale_rows"]) == count
        for key, _, _ in LAYERS:
            assert sum(round(q["n"]*q[key]) for q in quads.values()) == info["tool_totals"][key]
        for q, title in QUADS[0 if kind == "gene" else 1:]:
            stack = marks.pop(f"{kind}/{q}")
            assert len(stack) == 5
            values = quads[q]
            top = 530
            for m, (key, _, color) in zip(stack, LAYERS):
                v = values[key]
                top -= v*67
                verify(m, v, color, 55+index*59+(8 if kind=="drug" else 0), top, 40, v*67)
            total = values["total_tools_per_q"]
            assert abs((530-stack[-1]["y"])/67-total) <= .00501
            assert stack[0]["labels"] == [f"{total:.2f}", ("G: " if kind=="gene" else "D: ")+title]
            index += 1

        # Use the original explicit slug order independently of the name normalizer.
        slugs = (("hct116","hek293t","hepg2","k562") if kind=="gene" else
                 ("a_172","a498","bt_474","hct15","hepg2_c3a","lox_imvi","panc_1","sw480"))
        for i, (row, _) in enumerate(ROWS[kind]):
            for j, slug in enumerate(slugs):
                m, = marks.pop(row+"/"+COLS[kind][j])
                hits = info["unseen_cl_analog_combined"][row].get("cl_"+slug,0)
                den = info["unseen_cl_totals"][row]
                pct = hits*100/den
                pitch = 94 if kind=="gene" else 47
                verify(m, pct, ramp(pct), 112+j*pitch, (148 if kind=="gene" else 396)+67*i, pitch-3, 64)
                expected = f"{pct:g}%" if den==200 else f"{round(pct)}%"
                assert m["labels"] == [expected], m
                lo, hi = sorted((luminance(m["ink"]),luminance(m["color"])))
                assert (hi+.05)/(lo+.05) >= 4.5, m

        fields = ["dir_f1","spec_f1"] + (["unseen_spec"] if kind=="gene" else [])
        macro = data[BENCH[kind]]["macro"]
        for i, field in enumerate(fields):
            for j, prefix in enumerate(("GPT-6.3-Astra (Direct)", "Static Textbook (", "CellCodex")):
                scores, = [v for k, v in macro.items() if k == prefix or k.startswith(prefix)]
                v = scores[field]
                m, = marks.pop(f"{kind}/{field}/{j}")
                y = (151.5 if kind=="gene" else 389.5) + 74*i + 21*j
                verify(m, v, (LINE,OCHRE,TEAL)[j], 119, y, v*(473-119)/30, 17)
                assert m["labels"] == [f"{v:.1f}"], m
    assert not marks and len(dom["marks"]) == 74


def main():
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    def _audit(page, medium):
        dom = page.evaluate(CHECK)
        print(medium, dom["labels"], "labels, layout issues:", dom["issues"], flush=True)
        if dom["issues"]:
            raise RuntimeError(f"Figure layout check failed ({medium}): {dom['issues']}")
        verify_data(dom, payload)
        print("Verified 35 segments, 7 totals, 24 cells, 15 scores", flush=True)

    render_figure(html_text=html(payload), stem=STEM, width=WIDTH, height=HEIGHT, audit_fn=_audit)


if __name__ == "__main__":
    main()
