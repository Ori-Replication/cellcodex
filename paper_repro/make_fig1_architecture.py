#!/usr/bin/env python3
"""Build the CellCodex overview as standalone HTML and export it through Chromium."""
from __future__ import annotations

from html import escape
from math import cos, radians, sin
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from _render import DATA_PATH, FIG_DIR as FIG, REPO_ROOT as ROOT, render_figure

STEM = "fig1_architecture"
WIDTH, HEIGHT = 1440, 672
NAVY, TEAL, CORAL = "#1E3A5F", "#0F766E", "#C85A3F"
SLATE, LINE, WHITE = "#475569", "#CBD5E1", "#FFFFFF"
MIST, PALE = "#F8FAFC", "#F1F5F9"
BLUE, SEA = "#385F88", "#238981"

# Coordinates in the drawing and in the layout assertions are CSS pixels.
def rect(x, y, w, h, fill=WHITE, stroke="none", r=12, sw=1.2):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def dot(x, y, r, fill, stroke="none", sw=1.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def path(d, stroke, sw=1.6, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

def label(x, y, value, size=16, color=SLATE, bold=False, anchor="start"):
    # **...** marks emphasis within an otherwise continuous line.
    runs = escape(value).split("**")
    content = "".join(f'<tspan font-weight="700">{t}</tspan>' if i % 2 else t
                      for i, t in enumerate(runs))
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{700 if bold else 400}" fill="{color}">{content}</text>')

def block(name, bounds, *items):
    return f'<g data-region="{name}" data-box="{" ".join(map(str, bounds))}">\n' + "\n".join(items) + "\n</g>"

def icon(name, x, y, body, scale=1):
    return f'<g data-icon="{name}" transform="translate({x} {y}) scale({scale})">{body}</g>'

def arrow(d, color="flow", both=False):
    first = f'marker-start="url(#{color})"' if both else ""
    return path(d, {"flow":"#7288A0", "book":BLUE, "data":TEAL}[color], 2,
                extra=f'{first} marker-end="url(#{color})" data-wire="true"')

def markers():
    return "<defs>" + "".join(
        f'<marker id="{key}" markerWidth="10" markerHeight="10" refX="8" refY="5" '
        f'orient="auto-start-reverse" markerUnits="userSpaceOnUse">'
        f'<path d="M0 0 L9 5 L0 10 L2 5 Z" fill="{color}"/></marker>'
        for key, color in [("flow","#7288A0"), ("book", BLUE), ("data", TEAL)]) + "</defs>"

def crispri():
    # A bound repressor occludes a short DNA duplex.
    s = dot(33, 33, 33, "#E7F4F1")
    s += "".join(path(f"M{x} {y} V{66-y}", "#75B5AB", 1.7)
                 for x,y in [(9,26),(14,29),(23,38),(28,41),(34,40),(44,29),(49,25),(54,25),(59,28)])
    s += path("M6 25 C18 25 19 42 32 42 S45 17 60 29", TEAL, 2.6)
    s += path("M6 41 C18 41 19 24 32 24 S45 49 60 37", BLUE, 2.6)
    s += path("M22 30 Q17 21 26 17 Q30 10 38 15 Q48 14 47 24 Q52 32 44 37 L36 34 Q35 25 29 29 Z", NAVY, 1.8, "#7CA1C1")
    s += path("M22 34 L37 34 Q41 34 41 41 L41 47 Q41 54 47 53 Q52 51 48 46 L46 44", CORAL, 2.4)
    return icon("CRISPRi", 16, 96, s)

def molecule():
    s = dot(33,33,33,"#FCF0EB")
    s += path("M11 30 L23 23 L35 30 L35 44 L23 51 L11 44 Z M35 30 L47 23 L59 30 M47 23 V11 M35 44 L47 51 L55 46 M15 33 V41 M23 46 L31 42 M24 28 L30 31", NAVY, 2.3)
    for x,y,c in [(11,30,BLUE),(35,30,CORAL),(47,11,CORAL),(59,30,BLUE),(55,46,CORAL),(23,51,BLUE)]:
        s += dot(x,y,4,c,WHITE,1.2)
    return icon("compound", 303, 96, s)

def cell():
    s = path("M7 27 C14 10 30 2 46 6 C62 8 69 17 75 32 C81 47 70 70 54 74 C36 80 17 74 9 60 Q0 45 7 27Z", TEAL, 2.2, "#D8F0EB")
    s += path("M11 30 Q18 9 40 10 M68 54 Q62 69 47 70", "#72B9AC", 2)
    s += path("M21 38 Q22 22 40 22 Q56 23 57 40 Q56 58 38 59 Q20 57 21 38Z", BLUE, 1.8, "#B2D2E4")
    s += dot(35,38,7,BLUE) + dot(47,46,3,"#7099BB")
    s += path("M56 20 Q68 29 62 43 M54 26 Q59 30 59 35 M17 46 Q16 55 26 60", TEAL, 2)
    for x,y in [(19,26),(45,16),(37,65),(64,49),(15,39)]:
        s += dot(x,y,1.9,SEA)
    return icon("Jurkat cell", 642, 76, s)

def database():
    s = dot(60,60,60,"#E5F4F0")
    for i, shade in enumerate(["#81C3B7","#ADDCD2","#D3EEE7"]):
        y = 73 - 21*i
        s += path(f"M23 {y} A37 11 0 0 1 97 {y} V{y+17} A37 11 0 0 1 23 {y+17} Z", TEAL,2,shade)
        s += path(f"M23 {y} A37 11 0 0 0 97 {y}",TEAL,1.8)
        for x in (35,42):
            s += dot(x,y+(16 if x==35 else 18),1.9,TEAL)
    s += path("M23 31 A37 11 0 1 0 97 31 A37 11 0 1 0 23 31",TEAL,2,WHITE)
    s += rect(68,61,44,40,WHITE,TEAL,6,1.9)
    for row,values in enumerate([["#BFD6E5",CORAL,"#F2BEAD"],[SEA,"#B9E1DB","#A6C0DA"],["#F2BEAD","#6BAEA6",TEAL]]):
        for col,c in enumerate(values):
            s += rect(74+col*11,67+row*10,9,8,c,r=1)
    return icon("training records", 73, 227, s, .83)

def handbook():
    s = dot(60,60,60,"#E9F0F8")
    s += path("M10 35 Q39 29 60 41 Q83 29 110 35 V92 Q82 86 60 98 Q37 86 10 92Z",NAVY,2,"#8FB2D1")
    s += path("M16 25 Q41 21 60 34 Q79 21 104 25 V83 Q79 79 60 92 Q41 79 16 83Z",BLUE,2.1,WHITE)
    s += path("M60 34 V91 M53 37 V82", "#ABC2DA",1.5)
    s += path("M60 34 V92", BLUE,2)
    s += path("M24 37 Q34 36 46 40 M24 46 Q34 45 46 49 M24 54 Q34 53 46 57 M24 62 Q34 61 41 64", "#7499BE",2.3)
    s += path("M70 42 V71 M70 53 H81 M70 69 H81", BLUE,1.9)
    for x,y,w,col in [(66,36,14,TEAL),(79,49,16,BLUE),(79,65,16,BLUE)]:
        s += rect(x,y,w,8,col,r=2)
    s += path("M30 23 H39 V35 L34.5 32 L30 35Z", CORAL,1,CORAL)
    return icon("section hierarchy", 73, 437, s, .83)

def hub():
    s = dot(0,0,60, "#EEF4F9") + dot(0,0,49,NAVY)
    for a in [0,120,240]:
        # Specify the end points explicitly so rotated bounding rectangles
        # do not add invisible corners to the network's layout box.
        start, end = radians(a-150), radians(a-44)
        x, y = 57*cos(end), 57*sin(end)
        s += path(f"M{57*cos(start)} {57*sin(start)} A57 57 0 0 1 {x} {y}", "#76B6B0",2)
        s += dot(x,y,4.4,TEAL,WHITE,1.3)
    pts = [(-26,-15),(-26,15),(0,-27),(0,0),(0,27),(26,-15),(26,15)]
    for a,b in [(0,1),(0,2),(0,3),(1,3),(1,4),(2,3),(2,5),(3,4),(3,5),(3,6),(4,6),(5,6)]:
        x,y = pts[a]
        u,v = pts[b]
        s += path(f"M{x} {y} L{u} {v}", "#B3D4E5",1.8)
    for i,(x,y) in enumerate(pts):
        s += dot(x,y,7 if i==3 else 4.6, "#73D2C1" if i in (0,3,6) else WHITE)
    return icon("reasoning network",890,280,s)

def headers():
    return block("headers", (0,0,1440,44),
        label(1,30,"a",31,NAVY,True),label(36,30,"Offline Knowledge Construction",23,NAVY,True),
        label(585,29,"Training screens only",16,TEAL,True,"end"),
        label(620,30,"b",31,NAVY,True),label(655,30,"Online Tool-Guided Reasoning",23,NAVY,True),
        label(1435,29,"No task-specific training",16,TEAL,True,"end"))

def inputs():
    return block("training", (1,53,585,178),
        rect(1,53,584,125,MIST,LINE),
        label(293,84,"Training Perturbation Screens",20,NAVY,True,"middle"),
        path("M293 100 V159",LINE,1.2),crispri(),molecule(),
        label(94,123,"Genetic (CRISPRi)",17,NAVY,True),
        label(94,148,"**1,849** screens · **4** cell lines",15.5),
        label(381,123,"Chemical (Tahoe-100M)",17,NAVY,True),
        label(381,148,"**1,744** screens · **8** cell lines",15.5)) + block(
        "query", (620,53,1439,178),rect(620,53,819,125,MIST,LINE),cell(),
        label(745,108,"Perturbation Query",21,NAVY,True),
        label(745,137,"(Cell line, Perturbation[, Dose])",17),
        path("M1043 78 V153",LINE,1.2),
        rect(1103,76,275,38,"#E1F1ED",r=19),
        label(1240,101,"Unseen Jurkat · TMEM258",18,TEAL,True,"middle"),
        label(1240,141,"Unseen cell line and target",16,SLATE,False,"middle"))

def resources():
    return (path("M21 178 V497 Q21 510 34 510","#7288A0",2)
        +dot(21,300,4.4,"#7288A0")+arrow("M21 300 H45")+arrow("M32 510 H45")
        +block("database",(48,210,585,390),
            rect(48,210,537,180,WHITE,LINE),database(),
            label(123,350,"Quantitative",15,TEAL,True,"middle"),
            label(123,369,"records",15,TEAL,True,"middle"),
            label(202,247,"Experimental Database",20,TEAL,True),
            label(202,282,"Cross-line target records and individual screens",16),
            label(202,308,"Training cell-line and platform backdrops",16),
            label(202,344,"Tiered peer consensus",16,NAVY,True),
            label(202,368,"Drug screens centered by source line, aligned by dose",15))
        +block("handbook",(48,420,585,600),
            rect(48,420,537,180,WHITE,LINE),handbook(),
            label(123,560,"Predict–reflect",14.5,BLUE,True,"middle"),
            label(123,579,"offline synthesis",14.5,BLUE,True,"middle"),
            label(202,457,"Hierarchical Reference Handbook",20,NAVY,True),
            label(202,490,"Iterative prediction–error reflection on training screens",15),
            label(202,515,"Core modules, assay platforms, and training cell lines",15),
            label(202,540,"Fine-grained pathway and pharmacology sections",15),
            label(202,578,"45 genetic sections · 41 chemical sections",16,NAVY,True)))

def reasoning():
    return (arrow("M890 179 V213")+arrow("M890 427 V474")
        +arrow("M591 280 H821","data",True)
        +arrow("M591 452 H764 Q788 452 788 428 V337 Q788 313 812 313 H824","book",True)
        +block("database tools",(590,204,807,274),
            label(700,241,"Similar or individual",16,TEAL,True,"middle"),
            label(700,263,"screens and backdrops",16,TEAL,False,"middle"))
        +block("handbook tools",(588,355,785,441),
            label(689,408,"Read sections",16,BLUE,True,"middle"),
            label(689,430,"Search by keyword",16,BLUE,False,"middle"))
        +block("model",(792,217,988,424),hub(),
            label(890,366,"Frozen LLM",22,NAVY,True,"middle"),
            label(890,391,"GPT-6.3-Astra",17,SLATE,False,"middle"),
            label(890,417,"1–3 tool-use rounds",16,TEAL,True,"middle"))
        +path("M956 282 H999","#93AABD",1.6,extra='stroke-dasharray="3 5"')
        +block("case",(1001,210,1439,448),
            rect(1001,210,438,238,MIST,r=13),
            label(1024,242,"Jurkat · TMEM258",19,NAVY,True),
            label(1415,242,"Two retrieval rounds",15,SLATE,False,"end"),
            path("M1035 278 V375","#9CCBC4",2),
            dot(1035,276,12,TEAL),dot(1035,375,12,TEAL),
            label(1035,281,"1",15,WHITE,True,"middle"),
            label(1035,380,"2",15,WHITE,True,"middle"),
            label(1059,282,"Selects K562 as a related cell line",17,TEAL,True),
            label(1059,308,"Reads ER glycosylation and platform sections",16),
            label(1059,335,"Queries N-glycosylation peers  **DAD1, DDOST, ALG2**",15),
            label(1059,381,"Cross-checks ER chaperones",17,TEAL,True),
            label(1059,408,"HSP90B1, CALR, PDIA6",16,NAVY,True)))

def output():
    # Diverging bars share one linear scale. The zero-length predicted
    # downregulated series is explicitly labelled at the origin.
    bars = path("M765 519 V587", "#94A3B8", 1.4)
    for y, name, down, up in [(536,"Predicted",0,21),(571,"Observed",3,20)]:
        bars += label(639,y+5,name,15,NAVY,True)
        if down:
            bars += rect(765-5*down,y-7,5*down,14,TEAL,r=1.5)
        bars += label(757-5*down,y+5,str(down),15,TEAL,True,"end")
        bars += rect(765,y-7,up*5,14,CORAL,r=1.5)
        bars += label(773+up*5,y+5,str(up),15,CORAL,True)
    return block("output",(620,477,1439,600),
        rect(620,477,819,123,WHITE,LINE),
        label(758,509,"Down",15,TEAL,True,"end"),label(775,509,"Up",15,CORAL,True),
        bars,path("M911 494 V583",LINE,1.2),
        label(936,512,"Ranked Upregulated & Downregulated Genes",20,NAVY,True),
        label(936,545,"Selected hits",16,SLATE),
        label(1050,545,"DNAJB11+    HYOU1+    PPIB+    CANX+",17,CORAL,True),
        label(936,579,"**21** predicted vs. **23** true DEGs  ·  **Dir-F1 63.6**  ·  **P@20 70%**",16,NAVY))

def summary():
    return block("benchmark",(0,620,1440,672),
        rect(0,620,1440,52,PALE,r=9),
        label(720,652,"**960 held-out perturbations**  ·  **Genetic (560): 16.53 Dir-F1** (2.45× direct LLM, #1 on all 12 metrics)  ·  **Chemical (400): 27.53 Dir-F1** (18.0× direct LLM, 8/8 training CLs on unseen drugs)",15.5,NAVY,False,"middle"))

def html():
    body = "\n".join([markers(),headers(),inputs(),resources(),reasoning(),output(),summary()])
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>CellCodex | Architecture and perturbation prediction</title>
<style>
@page {{size: {WIDTH}px {HEIGHT}px; margin: 0}}
html,body,svg {{width:{WIDTH}px;height:{HEIGHT}px;margin:0;display:block;background:white}}
svg {{font-family:'Liberation Sans',Arial,sans-serif;stroke-linecap:round;stroke-linejoin:round;
     text-rendering:geometricPrecision; -webkit-print-color-adjust:exact; print-color-adjust:exact}}
text {{white-space:pre}}
</style>
<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
aria-label="CellCodex constructs two resources offline and consults them to predict differential expression.">
{body}
</svg></body></html>"""

CHECK = """() => {
  const svg = document.querySelector('svg'), outer = svg.getBoundingClientRect();
  const nodes = [...svg.querySelectorAll('text,[data-icon]')];
  const boxes = nodes.map(node => node.getBoundingClientRect());
  const issues = [];
  const name = n => n.dataset.icon || n.textContent;
  const overlap = (a,b) => a.left < b.right && a.right > b.left &&
                           a.top < b.bottom && a.bottom > b.top;
  nodes.forEach((node,i) => {
    const b = boxes[i], group = node.closest('[data-region]');
    const [l,t,r,d] = group.dataset.box.split(' ').map(Number);
    if (b.left < l || b.top < t || b.right > r || b.bottom > d)
      issues.push([group.dataset.region,name(node),b.toJSON()]);
    for (let j=0; j<i; ++j)
      if (overlap(b,boxes[j])) issues.push([name(node),name(nodes[j])]);
  });
  for (const wire of svg.querySelectorAll('[data-wire]')) {
    for (let i=0; i<=wire.getTotalLength(); i+=1) {
      const p = wire.getPointAtLength(i);
      const j = boxes.findIndex(b => p.x >= b.left-2 && p.x <= b.right+2 &&
                                      p.y >= b.top-2 && p.y <= b.bottom+2);
      if(j >= 0) {issues.push([wire.getAttribute('d'),name(nodes[j])]);break}
    }
  }
  for(const n of svg.querySelectorAll('rect,path,circle,text')) {
    if(n.closest('defs')) continue;
    const b = n.getBoundingClientRect(), s = parseFloat(getComputedStyle(n).strokeWidth)/2;
    const inset = getComputedStyle(n).stroke == 'none' ? 0 : s;
    if (b.left-inset < 0 || b.top-inset < 0 || b.right+inset > outer.width ||
        b.bottom+inset > outer.height) issues.push(['canvas',n.outerHTML.slice(0,85)]);
  }
  return {elements:nodes.length,issues};
}"""

def main():
    def _audit(page, medium):
        result = page.evaluate(CHECK)
        print(medium, result)
        if result["issues"]:
            raise RuntimeError(f"Figure layout check failed ({medium}): {result['issues']}")

    render_figure(html_text=html(), stem=STEM, width=WIDTH, height=HEIGHT, audit_fn=_audit)


if __name__ == "__main__":
    main()
