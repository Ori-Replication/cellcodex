#!/usr/bin/env python3
"""Generate ALL publication-grade EN and ZH LaTeX tables for CellCodex from `results/paper_data.json`.

Clean external-facing naming:
- Direct LLM comparator: GPT-6.3-Astra (Direct) / GPT-6.3-Astra（直接提问）.
- Training-free framing (never claims "zero-weight" for a frozen LLM).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

PAPER_REPRO = Path(__file__).resolve().parent
REPO_ROOT = PAPER_REPRO.parent
DATA_PATH = REPO_ROOT / "results" / "paper_data.json"
TAB_EN = PAPER_REPRO / "tables"
TAB_ZH = PAPER_REPRO / "tables_zh"
TAB_EN.mkdir(parents=True, exist_ok=True)
TAB_ZH.mkdir(parents=True, exist_ok=True)


def write_pair(filename: str, en_tex: str, zh_tex: str) -> None:
    (TAB_EN / filename).write_text(en_tex.strip() + "\n", encoding="utf-8")
    (TAB_ZH / filename).write_text(zh_tex.strip() + "\n", encoding="utf-8")
    print(f"Wrote tables/{filename} and tables_zh/{filename}")


def build_main_gene560_table(data: dict[str, Any]) -> None:
    mac = data["gene560"]["macro"]
    specs = [
        ("GPT-6.3-Astra (Direct)", "GPT-6.3-Astra（直接提问）", "GPT-6.3-Astra (Direct)", "0", "No", False),
        ("Static Textbook", "静态教科书", "Static Textbook (N=240)", "240", "No", False),
        ("Systema-Mean (Full)", "Systema-Mean（全量）", "Systema-Mean (Full)", "1,849", "No", True),
        ("Prompt-Ridge (Full)", "Prompt-Ridge（全量）", "Prompt-Ridge (Full)", "1,849", "No", True),
        ("scVI-Latent (Full)", "scVI-Latent（全量）", "scVI-Latent (Full)", "1,849", "Yes", True),
        ("Arc STATE-Canonical (Full)", "Arc STATE 经典版（全量）", "Arc STATE-Canonical (Full)", "1,849", "Yes", True),
        ("Arc STATE-DEHead (Full)", "Arc STATE-DEHead（全量）", "Arc STATE-DEHead (Full)", "1,849", "Yes", True),
        ("VCC-MLP (Full)", "VCC-MLP（全量）", "VCC-MLP (Full)", "1,849", "Yes", True),
        ("TxPert-KG-GAT (Full)", "TxPert-KG-GAT（全量）", "TxPert-KG-GAT (Full)", "1,849", "Yes", True),
        ("Arc PIE-PerceiverIO (Full)", "Arc PIE-PerceiverIO（全量）", "Arc PIE-PerceiverIO (Full)", "1,849", "Yes", True),
        ("BioEmb-Ridge (Full)", "BioEmb-Ridge（全量）", "BioEmb-Ridge (Full)", "1,849", "Yes", True),
        ("\\textbf{CellCodex (Ours)}", "\\textbf{CellCodex（本文）}", "CellCodex", "1,849", "\\textbf{No}", True),
    ]
    full_ks = [k for _, _, k, _, _, is_f in specs if is_f]
    m_keys = [
        "dir_f1", "idf_f1", "spec_f1", "p20", "dir_acc", "cent_pds", "scale_sp",
        "unseen_f1", "unseen_spec", "unseen_true_spec", "unseen_p20", "unseen_pds",
    ]
    best = {mk: max(mac[k][mk] for k in full_ks) for mk in m_keys}

    def fmt(v: float, mk: str, prec: int = 2, is_f: bool = False, pct: bool = False) -> str:
        if v < 0:
            s = f"$-${abs(v):.{prec}f}" + ("\\%" if pct else "")
        else:
            s = f"{v:.{prec}f}" + ("\\%" if pct else "")
        return f"\\textbf{{{s}}}" if (is_f and abs(v - best[mk]) < 1e-6) else s

    def _make(is_zh: bool) -> str:
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{3.4pt}",
            (
                "\\caption{\\textbf{560 条基因扰动基准评测总榜（三测试集宏平均）。}汇总 HCT116-Test（160）、RPE1-OOD（200）与 Jurkat-OOD（200）共 560 项留出 CRISPRi 扰动（含 260 条跨系已见靶点与 300 条未见靶点）。“未见基线”列标明模型是否使用未见测试细胞系（RPE1、Jurkat）的实测基线表达谱。CellCodex 基于冻结大模型（GPT-6.3-Astra），无需面向任务的训练。全量（$N = 1{,}849$）模型最优值加粗标出。}"
                if is_zh else
                "\\caption{\\textbf{Complete 560-perturbation genetic benchmark (three-suite macro average).} Aggregates all 560 held-out CRISPRi perturbations across HCT116-Test (160), RPE1-OOD (200), and Jurkat-OOD (200), comprising 260 cross-line targets and 300 unseen targets. ``Unseen $\\mu_0$'' indicates whether the model uses measured baseline expression profiles for unseen test cell lines (RPE1, Jurkat); ``U-'' columns report metrics restricted to the 300 unseen targets. CellCodex uses a frozen LLM (GPT-6.3-Astra) without task-specific training. Best values among full-data ($N = 1{,}849$) models are in bold.}"
            ),
            "\\label{tab:main_gene560}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{lrc|ccccccc|ccccc}",
            "\\toprule",
            (
                "模型 & $N$ & 未见基线 & Dir-F1 & IDF-F1 & SpecF1 & P@20 & DirAcc & Cent-PDS & Size-Corr & 未见 F1 & 未见 Spec & 未见真特 & 未见 P@20 & 未见 PDS \\\\"
                if is_zh else
                "Model & $N$ & Unseen $\\mu_0$ & Dir-F1 & IDF-F1 & SpecF1 & P@20 & DirAcc & Cent-PDS & Size-Corr & U-F1 & U-Spec & U-TrueSp & U-P@20 & U-PDS \\\\"
            ),
            "\\midrule",
        ]
        last_idx = len(specs) - 1
        for idx, (en_n, zh_n, k, n_s, u_ctrl, is_f) in enumerate(specs):
            if idx in (2, last_idx):
                lines.append("\\midrule")
            m = mac[k]
            pref = "\\rowcolor{RowHighlight} " if idx == last_idx else ""
            nm = zh_n if is_zh else en_n
            uc = ("是" if u_ctrl == "Yes" else ("\\textbf{否}" if idx == last_idx else "否")) if is_zh else u_ctrl
            lines.append(
                f"{pref}{nm} & {n_s} & {uc} & "
                f"{fmt(m['dir_f1'],'dir_f1',2,is_f)} & {fmt(m['idf_f1'],'idf_f1',2,is_f)} & "
                f"{fmt(m['spec_f1'],'spec_f1',2,is_f)} & {fmt(m['p20'],'p20',2,is_f)} & "
                f"{fmt(m['dir_acc'],'dir_acc',1,is_f,True)} & {fmt(m['cent_pds'],'cent_pds',3,is_f)} & "
                f"{fmt(m['scale_sp'],'scale_sp',3,is_f)} & {fmt(m['unseen_f1'],'unseen_f1',2,is_f)} & "
                f"{fmt(m['unseen_spec'],'unseen_spec',2,is_f)} & {fmt(m['unseen_true_spec'],'unseen_true_spec',2,is_f)} & "
                f"{fmt(m['unseen_p20'],'unseen_p20',1,is_f)} & {fmt(m['unseen_pds'],'unseen_pds',3,is_f)} \\\\"
            )
        lines.extend(["\\bottomrule", "\\end{tabular}}", "\\end{table*}"])
        return "\n".join(lines)

    write_pair("tab_main_gene560.tex", _make(False), _make(True))


def build_main_drug400_table(data: dict[str, Any]) -> None:
    ps = data["drug400"]["per_suite"]
    mac = data["drug400"]["macro"]
    specs = [
        ("GPT-6.3-Astra (Direct)", "GPT-6.3-Astra（直接提问）", "GPT-6.3-Astra (Direct)", "0", "No", False),
        ("Static Textbook", "静态教科书", "Static Textbook (N=160)", "160", "No", False),
        ("Systema-Mean (Full)", "Systema-Mean（全量）", "Systema-Mean (Full)", "1,744", "No", True),
        ("Prompt-Ridge (Full)", "Prompt-Ridge（全量）", "Prompt-Ridge (Full)", "1,744", "No", True),
        ("scVI-Latent (Full)", "scVI-Latent（全量）", "scVI-Latent (Full)", "1,744", "Yes", True),
        ("Arc STATE-Canonical (Full)", "Arc STATE 经典版（全量）", "Arc STATE-Canonical (Full)", "1,744", "Yes", True),
        ("Arc STATE-DEHead (Full)", "Arc STATE-DEHead（全量）", "Arc STATE-DEHead (Full)", "1,744", "Yes", True),
        ("chemCPA (Full)", "chemCPA（全量）", "chemCPA (Full)", "1,744", "Yes", True),
        ("VCC-MLP (Full)", "VCC-MLP（全量）", "VCC-MLP (Full)", "1,744", "Yes", True),
        ("BioEmb-Ridge (Full)", "BioEmb-Ridge（全量）", "BioEmb-Ridge (Full)", "1,744", "Yes", True),
        ("Arc PIE-PerceiverIO (Full)", "Arc PIE-PerceiverIO（全量）", "Arc PIE-PerceiverIO (Full)", "1,744", "Yes", True),
        ("\\textbf{CellCodex (Ours)}", "\\textbf{CellCodex（本文）}", "CellCodex", "1,744", "\\textbf{No}", True),
    ]
    full_ks = [k for _, _, k, _, _, is_f in specs if is_f]

    best_u = {mk: max(ps["drug_unseen_200"][k][mk] for k in full_ks) for mk in ("dir_f1", "spec_f1", "p20", "cent_pds")}
    best_o = {mk: max(ps["drug_ood_cl_200"][k][mk] for k in full_ks) for mk in ("dir_f1", "spec_f1", "p20", "dir_acc", "cent_pds")}
    best_m = {mk: max(mac[k][mk] for k in full_ks) for mk in ("dir_f1", "spec_f1", "p20", "dir_acc", "cent_pds", "scale_sp")}

    def fmt(v: float, best_v: float, prec: int, is_f: bool, pct: bool = False) -> str:
        s = f"{v:.{prec}f}" + ("\\%" if pct else "")
        return f"\\textbf{{{s}}}" if (is_f and abs(v - best_v) < 1e-6) else s

    def _make(is_zh: bool) -> str:
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{3.3pt}",
            (
                "\\caption{\\textbf{400 条 Tahoe-100M 药物扰动基准评测总榜。}评测 8 株训练癌细胞系上的 200 条未见药物扰动，以及留出细胞系 A549 与 HT-29 上的 200 条药物扰动（含 100 条已见药与 100 条未见药）。“未见基线”列标明模型是否使用 A549 与 HT-29 的实测基线表达谱。CellCodex 无需面向任务的训练。全量（$N = 1{,}744$）模型最优值加粗标出。}"
                if is_zh else
                "\\caption{\\textbf{Complete 400-perturbation Tahoe-100M chemical benchmark.} Evaluates 200 unseen drugs across 8 training cancer lines and 200 drug perturbations in held-out A549 and HT-29 cell lines (100 seen drugs and 100 unseen drugs). ``U-$\\mu_0$'' indicates whether the model uses measured baseline expression profiles for A549 and HT-29. CellCodex operates without task-specific training. Best values among full-data ($N = 1{,}744$) models are in bold.}"
            ),
            "\\label{tab:main_drug400}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{lrc|cccc|cccc|ccccc}",
            "\\toprule",
            (
                "& & & \\multicolumn{4}{c|}{未见药物（200，8 训练系）} & \\multicolumn{4}{c|}{未见细胞系（200，A549/HT-29）} & \\multicolumn{5}{c}{400 题双集宏平均} \\\\"
                if is_zh else
                "& & & \\multicolumn{4}{c|}{Unseen-Target Drugs (200)} & \\multicolumn{4}{c|}{Unseen-Line Drugs (200)} & \\multicolumn{5}{c}{Two-Suite Macro (400)} \\\\"
            ),
            (
                "模型 & $N$ & 未见基线 & F1 & Spec & P@20 & PDS & F1 & P@20 & DirAcc & PDS & Dir-F1 & SpecF1 & P@20 & DirAcc & PDS \\\\"
                if is_zh else
                "Model & $N$ & U-$\\mu_0$ & F1 & Spec & P@20 & PDS & F1 & P@20 & DirAcc & PDS & Dir-F1 & SpecF1 & P@20 & DirAcc & PDS \\\\"
            ),
            "\\midrule",
        ]
        last_idx = len(specs) - 1
        for idx, (en_n, zh_n, k, n_s, u_ctrl, is_f) in enumerate(specs):
            if idx in (2, last_idx):
                lines.append("\\midrule")
            u = ps["drug_unseen_200"][k]
            o = ps["drug_ood_cl_200"][k]
            m = mac[k]
            pref = "\\rowcolor{RowHighlight} " if idx == last_idx else ""
            nm = zh_n if is_zh else en_n
            uc = ("是" if u_ctrl == "Yes" else ("\\textbf{否}" if idx == last_idx else "否")) if is_zh else u_ctrl
            lines.append(
                f"{pref}{nm} & {n_s} & {uc} & "
                f"{fmt(u['dir_f1'], best_u['dir_f1'], 2, is_f)} & {fmt(u['spec_f1'], best_u['spec_f1'], 2, is_f)} & "
                f"{fmt(u['p20'], best_u['p20'], 1, is_f)} & {fmt(u['cent_pds'], best_u['cent_pds'], 3, is_f)} & "
                f"{fmt(o['dir_f1'], best_o['dir_f1'], 2, is_f)} & {fmt(o['p20'], best_o['p20'], 1, is_f)} & "
                f"{fmt(o['dir_acc'], best_o['dir_acc'], 1, is_f, True)} & {fmt(o['cent_pds'], best_o['cent_pds'], 3, is_f)} & "
                f"{fmt(m['dir_f1'], best_m['dir_f1'], 2, is_f)} & {fmt(m['spec_f1'], best_m['spec_f1'], 2, is_f)} & "
                f"{fmt(m['p20'], best_m['p20'], 1, is_f)} & {fmt(m['dir_acc'], best_m['dir_acc'], 1, is_f, True)} & "
                f"{fmt(m['cent_pds'], best_m['cent_pds'], 3, is_f)} \\\\"
            )
        lines.extend(["\\bottomrule", "\\end{tabular}}", "\\end{table*}"])
        return "\n".join(lines)

    write_pair("tab_main_drug400.tex", _make(False), _make(True))


def build_evolution_ablation_table(data: dict[str, Any]) -> None:
    """Clean 960-query comparison of Direct GPT-6.3-Astra vs Static Textbook vs CellCodex across all quadrants."""
    g_mac = data["gene560"]["macro"]
    g_q = data["gene560"]["quadrants"]
    d_mac = data["drug400"]["macro"]
    d_ps = data["drug400"]["per_suite"]

    def _make(is_zh: bool) -> str:
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{3.8pt}",
            (
                "\\caption{\\textbf{同一冻结模型（GPT-6.3-Astra）在不同知识与工具配置下的对照评测（全部 960 项测试）。}对比单轮直接提问、仅附静态参考手册以及完整 CellCodex（实验数据库、分级参考手册与多轮工具调用）在 560 项基因与 400 项药物扰动上的表现。}"
                if is_zh else
                "\\caption{\\textbf{Controlled comparison over the identical frozen backbone (GPT-6.3-Astra) across all 960 held-out perturbations.} Compares direct prompting, a static compiled handbook without database tools, and full CellCodex (Experimental Database, Reference Handbook, and multi-turn tool use) across genetic (560) and chemical (400) benchmarks.}"
            ),
            "\\label{tab:evolution_ablation}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{llccccccc}",
            "\\toprule",
            (
                "模态与系统配置 & 知识与推理形态 & Dir-F1 & SpecF1 & P@20 & DirAcc & Cent-PDS & Size-Corr & $n_{\\text{pred}}$ \\\\"
                if is_zh else
                "Modality \\& System Variant & Knowledge \\& Inference Setup & Dir-F1 & SpecF1 & P@20 & DirAcc & Cent-PDS & Size-Corr & $n_{\\text{pred}}$ \\\\"
            ),
            "\\midrule",
            f"\\multicolumn{{9}}{{l}}{{\\textit{{{'基因扰动基准（560 项，三测试集宏平均）' if is_zh else 'Genetic Track: 560-Perturbation Benchmark (3-Suite Macro)'}}}}} \\\\",
        ]
        g_rows = [
            ("GPT-6.3-Astra (Direct)", "GPT-6.3-Astra（直接提问）", "Direct prompting ($N=0$)", "直接单轮提问（$N=0$）", "GPT-6.3-Astra (Direct)", False),
            ("Static Textbook", "静态教科书", "Reflection-compiled handbook only ($N=240$)", "仅反思编纂静态手册（$N=240$）", "Static Textbook (N=240)", False),
            ("\\textbf{CellCodex (Ours)}", "\\textbf{CellCodex（本文）}", "\\textbf{Database + 45-section Handbook + tools ($N=1{,}849$)}", "\\textbf{实验数据库 + 45 节手册 + 工具调用（$N=1{,}849$）}", "CellCodex", True),
        ]
        for en_n, zh_n, en_d, zh_d, k, hi in g_rows:
            m = g_mac[k]
            pref = "\\rowcolor{RowHighlight} " if hi else ""
            b = (lambda s: f"\\textbf{{{s}}}") if hi else (lambda s: s)
            s_f1, s_sf, s_p20 = f"{m['dir_f1']:.2f}", f"{m['spec_f1']:.2f}", f"{m['p20']:.2f}"
            s_da, s_pds, s_sp, s_np = f"{m['dir_acc']:.1f}\\%", f"{m['cent_pds']:.3f}", f"{m['scale_sp']:.3f}", f"{m['n_pred']:.1f}"
            lines.append(
                f"{pref}{zh_n if is_zh else en_n} & {zh_d if is_zh else en_d} & "
                f"{b(s_f1)} & {b(s_sf)} & {b(s_p20)} & {b(s_da)} & {b(s_pds)} & {b(s_sp)} & {s_np} \\\\"
            )

        # Quadrant Dir-F1 / SpecF1 summary for Gene 560
        g_direct_q = g_q["GPT-6.3-Astra (Direct)"]
        g_book_q = g_q["Static Textbook (N=240)"]
        g_cc_q = g_q["CellCodex"]
        lines.append(
            f"\\multicolumn{{9}}{{l}}{{\\footnotesize\\color{{SlateGray}} "
            + (
                f"基因四象限 Dir-F1（直接提问 $\\rightarrow$ 静态教科书 $\\rightarrow$ CellCodex）："
                f"双已知 {g_direct_q['id_seen']['f1']:.1f} $\\rightarrow$ {g_book_q['id_seen']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['id_seen']['f1']:.1f}}}；"
                f"未见靶点 {g_direct_q['id_unseen']['f1']:.1f} $\\rightarrow$ {g_book_q['id_unseen']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['id_unseen']['f1']:.1f}}}；"
                f"未见细胞系 {g_direct_q['ood_cl_seen']['f1']:.1f} $\\rightarrow$ {g_book_q['ood_cl_seen']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['ood_cl_seen']['f1']:.1f}}}；"
                f"双重未见 {g_direct_q['double_ood']['f1']:.1f} $\\rightarrow$ {g_book_q['double_ood']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['double_ood']['f1']:.1f}}}。"
                if is_zh else
                f"Genetic 4-quadrant Dir-F1 (Direct $\\rightarrow$ Static Textbook $\\rightarrow$ CellCodex): "
                f"Seen--Seen {g_direct_q['id_seen']['f1']:.1f} $\\rightarrow$ {g_book_q['id_seen']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['id_seen']['f1']:.1f}}}; "
                f"Unseen-Target {g_direct_q['id_unseen']['f1']:.1f} $\\rightarrow$ {g_book_q['id_unseen']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['id_unseen']['f1']:.1f}}}; "
                f"Unseen-Line {g_direct_q['ood_cl_seen']['f1']:.1f} $\\rightarrow$ {g_book_q['ood_cl_seen']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['ood_cl_seen']['f1']:.1f}}}; "
                f"Dual-Unseen {g_direct_q['double_ood']['f1']:.1f} $\\rightarrow$ {g_book_q['double_ood']['f1']:.1f} $\\rightarrow$ \\textbf{{{g_cc_q['double_ood']['f1']:.1f}}}."
            )
            + "} \\\\"
        )

        lines.append("\\midrule")
        lines.append(
            f"\\multicolumn{{9}}{{l}}{{\\textit{{{'Tahoe-100M 药物基准（400 项，双集宏平均）' if is_zh else 'Chemical Track: 400-Perturbation Tahoe-100M Benchmark (2-Suite Macro)'}}}}} \\\\"
        )
        d_rows = [
            ("GPT-6.3-Astra (Direct)", "GPT-6.3-Astra（直接提问）", "Direct prompting ($N=0$)", "直接单轮提问（$N=0$）", "GPT-6.3-Astra (Direct)", False),
            ("Static Textbook", "静态教科书", "Reflection-compiled pharmacology handbook ($N=160$)", "仅反思编纂静态药理手册（$N=160$）", "Static Textbook (N=160)", False),
            ("\\textbf{CellCodex (Ours)}", "\\textbf{CellCodex（本文）}", "\\textbf{CL-centered Database + 41-section Handbook + tools ($N=1{,}744$)}", "\\textbf{中心化数据库 + 41 节手册 + 工具调用（$N=1{,}744$）}", "CellCodex", True),
        ]
        for en_n, zh_n, en_d, zh_d, k, hi in d_rows:
            m = d_mac[k]
            pref = "\\rowcolor{RowHighlight} " if hi else ""
            b = (lambda s: f"\\textbf{{{s}}}") if hi else (lambda s: s)
            s_f1, s_sf, s_p20 = f"{m['dir_f1']:.2f}", f"{m['spec_f1']:.2f}", f"{m['p20']:.2f}"
            s_da, s_pds, s_sp, s_np = f"{m['dir_acc']:.1f}\\%", f"{m['cent_pds']:.3f}", f"{m['scale_sp']:.3f}", f"{m['n_pred']:.1f}"
            lines.append(
                f"{pref}{zh_n if is_zh else en_n} & {zh_d if is_zh else en_d} & "
                f"{b(s_f1)} & {b(s_sf)} & {b(s_p20)} & {b(s_da)} & {b(s_pds)} & {b(s_sp)} & {s_np} \\\\"
            )

        du_z = d_ps["drug_unseen_200"]["GPT-6.3-Astra (Direct)"]["dir_f1"]
        du_b = d_ps["drug_unseen_200"]["Static Textbook (N=160)"]["dir_f1"]
        du_c = d_ps["drug_unseen_200"]["CellCodex"]["dir_f1"]
        do_z = d_ps["drug_ood_cl_200"]["GPT-6.3-Astra (Direct)"]["by_quad"]
        do_b = d_ps["drug_ood_cl_200"]["Static Textbook (N=160)"]["by_quad"]
        do_c = d_ps["drug_ood_cl_200"]["CellCodex"]["by_quad"]
        lines.append(
            f"\\multicolumn{{9}}{{l}}{{\\footnotesize\\color{{SlateGray}} "
            + (
                f"药物三象限 Dir-F1（直接提问 $\\rightarrow$ 静态教科书 $\\rightarrow$ CellCodex）："
                f"未见药物 {du_z:.1f} $\\rightarrow$ {du_b:.1f} $\\rightarrow$ \\textbf{{{du_c:.1f}}}；"
                f"未见细胞系已见药 {do_z['ood_cl_seen']['f1']:.1f} $\\rightarrow$ {do_b['ood_cl_seen']['f1']:.1f} $\\rightarrow$ \\textbf{{{do_c['ood_cl_seen']['f1']:.1f}}}；"
                f"双重未见药 {do_z['double_ood']['f1']:.1f} $\\rightarrow$ {do_b['double_ood']['f1']:.1f} $\\rightarrow$ \\textbf{{{do_c['double_ood']['f1']:.1f}}}。"
                if is_zh else
                f"Chemical 3-quadrant Dir-F1 (Direct $\\rightarrow$ Static Textbook $\\rightarrow$ CellCodex): "
                f"Unseen-Target {du_z:.1f} $\\rightarrow$ {du_b:.1f} $\\rightarrow$ \\textbf{{{du_c:.1f}}}; "
                f"Unseen-Line {do_z['ood_cl_seen']['f1']:.1f} $\\rightarrow$ {do_b['ood_cl_seen']['f1']:.1f} $\\rightarrow$ \\textbf{{{do_c['ood_cl_seen']['f1']:.1f}}}; "
                f"Dual-Unseen {do_z['double_ood']['f1']:.1f} $\\rightarrow$ {do_b['double_ood']['f1']:.1f} $\\rightarrow$ \\textbf{{{do_c['double_ood']['f1']:.1f}}}."
            )
            + "} \\\\"
        )
        lines.extend(["\\bottomrule", "\\end{tabular}}", "\\end{table*}"])
        return "\n".join(lines)

    write_pair("tab_evolution_ablation.tex", _make(False), _make(True))


def build_agent_telemetry_table(data: dict[str, Any]) -> None:
    gt = data["agent_telemetry"]["gene"]
    dt = data["agent_telemetry"]["drug"]

    def _make(is_zh: bool) -> str:
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{4.0pt}",
            (
                "\\caption{\\textbf{全部 960 项测试查询的工具调用统计（560 项基因与 400 项药物）。}按泛化象限报告五项检索工具的单题平均调用次数、单题翻阅手册小节数及收敛轮次。在缺少跨系同靶点记录的未见靶点与未见药物上，模型主动增加相似实验与单条对照查询。}"
                if is_zh else
                "\\caption{\\textbf{Tool-use statistics across all 960 held-out queries (560 genetic and 400 chemical).} Reports mean calls per query across the five retrieval tools by generalization quadrant, together with mean reasoning rounds and handbook sections read. On unseen targets and drugs lacking cross-line records, CellCodex increases similar-experiment and individual-control queries.}"
            ),
            "\\label{tab:agent_telemetry}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{llrrrrrrr}",
            "\\toprule",
            (
                "模态 & 象限 / 汇总 & 题数 & 总工具/题 & 翻手册节 & 搜手册 & 查相似组 & 查单条对照 & 查背景表 \\\\"
                if is_zh else
                "Modality & Quadrant / Overall & $n$ & Tools/Q & ReadBook & SearchBook & SimilarExp & IndivExp & Backdrop \\\\"
            ),
            "\\midrule",
        ]
        q_labels = {
            "id_seen": ("Seen--Seen", "双已知"),
            "id_unseen": ("Unseen-Target", "未见靶点"),
            "ood_cl_seen": ("Unseen-Line", "未见细胞系"),
            "double_ood": ("Dual-Unseen", "双重未见"),
        }
        for mod_en, mod_zh, t in [("Genetic", "基因", gt), ("Chemical", "药物", dt)]:
            for qk in ("id_seen", "id_unseen", "ood_cl_seen", "double_ood"):
                if qk not in t["by_quadrant"]:
                    continue
                q = t["by_quadrant"][qk]
                ql = q_labels[qk][1] if is_zh else q_labels[qk][0]
                lines.append(
                    f"{mod_zh if is_zh else mod_en} & {ql} & {q['n']} & {q['total_tools_per_q']:.2f} & "
                    f"{q['read_handbook_sections']:.2f} & {q['search_handbook']:.2f} & "
                    f"{q['query_similar_experiments']:.2f} & {q['query_individual_experiments']:.2f} & "
                    f"{q['query_backdrop']:.2f} \\\\"
                )
            tp = t["tool_per_query"]
            ov_lbl = f"\\textbf{{合计（均值 {t['mean_turns']:.2f} 轮，翻 {t['mean_sections_read_per_query']:.1f} 节）}}" if is_zh else f"\\textbf{{All ({t['mean_turns']:.2f} turns, {t['mean_sections_read_per_query']:.1f} sections/Q)}}"
            lines.append(
                f"\\rowcolor{{RowHighlight}} \\textbf{{{mod_zh if is_zh else mod_en}}} & {ov_lbl} & \\textbf{{{t['n_completed']}}} & "
                f"\\textbf{{{t['mean_lookup_tools_per_query']:.2f}}} & {tp['read_handbook_sections']:.2f} & "
                f"{tp['search_handbook']:.2f} & {tp['query_similar_experiments']:.2f} & "
                f"{tp['query_individual_experiments']:.2f} & {tp['query_backdrop']:.2f} \\\\"
            )
            if mod_en == "Genetic":
                lines.append("\\midrule")
        lines.extend(["\\bottomrule", "\\end{tabular}}", "\\end{table*}"])
        return "\n".join(lines)

    write_pair("tab_agent_telemetry.tex", _make(False), _make(True))


def build_splits_appendix_table(data: dict[str, Any]) -> None:
    en = r"""
\begin{table*}[ht!]
\centering
\small
\setlength{\tabcolsep}{4.5pt}
\caption{\textbf{Benchmark dataset partitions across genetic and chemical modalities (960 held-out test perturbations).} Genetic screens combine Replogle--Nadig and X-Atlas/Orion CRISPRi datasets across six human cell lines; chemical screens come from Tahoe-100M across ten cancer cell lines. CellCodex uses training data only and does not use baseline expression profiles for the four unseen test cell lines (RPE1, Jurkat, A549, HT-29).}
\label{tab:app_splits}
\resizebox{\textwidth}{!}{%
\begin{tabular}{llrrrl}
\toprule
Modality & Partition & Cell Lines & Perturbations & Unique Targets & Evaluation Quadrants \\
\midrule
Genetic (CRISPRi) & Training & HCT116, HEK293T, K562, HepG2 & 1,849 & 1,399 & Database \& reference handbook source \\
Genetic (CRISPRi) & Validation & HCT116 & 120 & 120 & 40 Seen--Seen, 80 Unseen-Target (baseline tuning) \\
Genetic (CRISPRi) & HCT116-Test & HCT116 & 160 & 160 & 60 Seen--Seen, 100 Unseen-Target \\
Genetic (CRISPRi) & RPE1-OOD & RPE1 (unseen) & 200 & 200 & 100 Unseen-Line, 100 Dual-Unseen \\
Genetic (CRISPRi) & Jurkat-OOD & Jurkat (unseen) & 200 & 200 & 100 Unseen-Line, 100 Dual-Unseen \\
\midrule
Chemical (Tahoe-100M) & Training & 8 cancer lines & 1,744 & 218 & Database \& reference handbook source \\
Chemical (Tahoe-100M) & Validation & 8 cancer lines & 192 & 24 & Held-out compounds (baseline tuning) \\
Chemical (Tahoe-100M) & Unseen-Target Drugs & 8 cancer lines & 200 & 50 & 200 Unseen-Target (25 per training line) \\
Chemical (Tahoe-100M) & Unseen-Line Drugs & A549, HT-29 (unseen) & 200 & 100 & 100 Unseen-Line (51/49), 100 Dual-Unseen (50/50) \\
\bottomrule
\end{tabular}}
\end{table*}
"""
    zh = r"""
\begin{table*}[ht!]
\centering
\small
\setlength{\tabcolsep}{4.5pt}
\caption{\textbf{基因与化学双模态基准数据集划分明细（共 960 项留出测试扰动）。}基因数据整合 Replogle--Nadig 与 X-Atlas/Orion 六株人类细胞系 CRISPRi 图谱；药物数据来自 Tahoe-100M 十株癌细胞系图谱。CellCodex 仅基于训练集构建知识库，且不使用四株未见测试细胞系（RPE1、Jurkat、A549、HT-29）的基线表达谱。}
\label{tab:app_splits}
\resizebox{\textwidth}{!}{%
\begin{tabular}{llrrrl}
\toprule
模态 & 划分集 & 细胞系 & 扰动样本数 & 独立靶点/药物 & 评测象限组成 \\
\midrule
基因（CRISPRi） & 训练集 & HCT116、HEK293T、K562、HepG2 & 1,849 & 1,399 & 实验数据库与参考手册唯一来源 \\
基因（CRISPRi） & 验证集 & HCT116 & 120 & 120 & 40 双已知、80 未见靶点（用于基线调参） \\
基因（CRISPRi） & HCT116-Test & HCT116 & 160 & 160 & 60 双已知、100 未见靶点 \\
基因（CRISPRi） & RPE1-OOD & RPE1（未见） & 200 & 200 & 100 未见细胞系、100 双重未见 \\
基因（CRISPRi） & Jurkat-OOD & Jurkat（未见） & 200 & 200 & 100 未见细胞系、100 双重未见 \\
\midrule
化学（Tahoe-100M） & 训练集 & 8 株训练癌细胞系 & 1,744 & 218 & 实验数据库与参考手册唯一来源 \\
化学（Tahoe-100M） & 验证集 & 8 株训练癌细胞系 & 192 & 24 & 留出化合物（用于基线调参） \\
化学（Tahoe-100M） & 未见药物 & 8 株训练癌细胞系 & 200 & 50 & 200 未见药物（每系 25 条） \\
化学（Tahoe-100M） & 未见细胞系药物 & A549、HT-29（未见） & 200 & 100 & 100 未见细胞系（51/49）、100 双重未见（50/50） \\
\bottomrule
\end{tabular}}
\end{table*}
"""
    write_pair("tab_app_splits.tex", en, zh)


def build_gene560_suites_appendix_table(data: dict[str, Any]) -> None:
    ps = data["gene560"]["per_suite"]
    specs = [
        ("GPT-6.3-Astra (Direct)", "GPT-6.3-Astra（直接提问）", "GPT-6.3-Astra (Direct)"),
        ("Static Textbook", "静态教科书", "Static Textbook (N=240)"),
        ("Systema-Mean (Full)", "Systema-Mean（全量）", "Systema-Mean (Full)"),
        ("Prompt-Ridge (Full)", "Prompt-Ridge（全量）", "Prompt-Ridge (Full)"),
        ("scVI-Latent (Full)", "scVI-Latent（全量）", "scVI-Latent (Full)"),
        ("Arc STATE-DEHead (Full)", "Arc STATE-DEHead（全量）", "Arc STATE-DEHead (Full)"),
        ("VCC-MLP (Full)", "VCC-MLP（全量）", "VCC-MLP (Full)"),
        ("TxPert-KG-GAT (Full)", "TxPert-KG-GAT（全量）", "TxPert-KG-GAT (Full)"),
        ("Arc PIE-PerceiverIO (Full)", "Arc PIE-PerceiverIO（全量）", "Arc PIE-PerceiverIO (Full)"),
        ("BioEmb-Ridge (Full)", "BioEmb-Ridge（全量）", "BioEmb-Ridge (Full)"),
        ("\\textbf{CellCodex (Ours)}", "\\textbf{CellCodex（本文）}", "CellCodex"),
    ]
    full_ks = [k for _, _, k in specs[2:]]
    suites = ["test_hct116_160", "ood_rpe1_200", "ood_jurkat_200"]
    best = {}
    for s in suites:
        for mk in ("dir_f1", "spec_f1", "p20", "cent_pds"):
            best[(s, mk)] = max(ps[s][k]["all"][mk] for k in full_ks)

    def fmt(s: str, v: float, mk: str, prec: int, is_f: bool) -> str:
        txt = f"{v:.{prec}f}"
        return f"\\textbf{{{txt}}}" if (is_f and abs(v - best[(s, mk)]) < 1e-6) else txt

    def _make(is_zh: bool) -> str:
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{3.5pt}",
            (
                "\\caption{\\textbf{560 条正式基因扰动三测试集分项成绩明细。}分别汇报 HCT116-Test（160）、RPE1-OOD（200）与 Jurkat-OOD（200）上的 Dir-F1、SpecF1、P@20 与 Cent-PDS。加粗标出全量模型最优值。}"
                if is_zh else
                "\\caption{\\textbf{Per-suite breakdown of the complete 560-perturbation formal genetic benchmark.} Reports Dir-F1, SpecF1, P@20, and Cent-PDS separately for HCT116-Test (160), RPE1-OOD (200), and Jurkat-OOD (200). Best values among full-data models are in bold.}"
            ),
            "\\label{tab:app_gene560_suites}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{l|cccc|cccc|cccc}",
            "\\toprule",
            (
                "& \\multicolumn{4}{c|}{HCT116-Test（160）} & \\multicolumn{4}{c|}{RPE1-OOD（200）} & \\multicolumn{4}{c}{Jurkat-OOD（200）} \\\\"
                if is_zh else
                "& \\multicolumn{4}{c|}{HCT116-Test (160)} & \\multicolumn{4}{c|}{RPE1-OOD (200)} & \\multicolumn{4}{c}{Jurkat-OOD (200)} \\\\"
            ),
            (
                "模型 & F1 & Spec & P@20 & PDS & F1 & Spec & P@20 & PDS & F1 & Spec & P@20 & PDS \\\\"
                if is_zh else
                "Model & F1 & Spec & P@20 & PDS & F1 & Spec & P@20 & PDS & F1 & Spec & P@20 & PDS \\\\"
            ),
            "\\midrule",
        ]
        last_idx = len(specs) - 1
        for idx, (en_n, zh_n, k) in enumerate(specs):
            if idx in (2, last_idx):
                lines.append("\\midrule")
            is_f = idx >= 2
            pref = "\\rowcolor{RowHighlight} " if idx == last_idx else ""
            nm = zh_n if is_zh else en_n
            cells = []
            for s in suites:
                m = ps[s][k]["all"]
                cells.extend([
                    fmt(s, m["dir_f1"], "dir_f1", 2, is_f),
                    fmt(s, m["spec_f1"], "spec_f1", 2, is_f),
                    fmt(s, m["p20"], "p20", 1, is_f),
                    fmt(s, m["cent_pds"], "cent_pds", 3, is_f),
                ])
            lines.append(f"{pref}{nm} & " + " & ".join(cells) + " \\\\")
        lines.extend(["\\bottomrule", "\\end{tabular}}", "\\end{table*}"])
        return "\n".join(lines)

    write_pair("tab_app_gene560_suites.tex", _make(False), _make(True))


def build_drug400_cl_appendix_table(data: dict[str, Any]) -> None:
    ps = data["drug400"]["per_suite"]
    cls_seen = ["A-172", "A498", "BT-474", "HCT15", "HepG2/C3A", "LOX-IMVI", "PANC-1", "SW480"]
    cls_unseen = ["A549", "HT-29"]
    arms = [
        ("Arc STATE-DEHead (Full)", "STATE-DEHead"),
        ("chemCPA (Full)", "chemCPA"),
        ("BioEmb-Ridge (Full)", "BioEmb"),
        ("Arc PIE-PerceiverIO (Full)", "Arc PIE"),
        ("CellCodex", "\\textbf{CellCodex}"),
    ]

    def _make(is_zh: bool) -> str:
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{4.0pt}",
            (
                "\\caption{\\textbf{400 条 Tahoe-100M 药物评测按 10 株癌细胞系分项明细（Dir-F1 / P@20）。}前 8 株为训练细胞系（每系 25 项未见药物），后 2 株 A549（101 项）与 HT-29（99 项）为留出的未见细胞系。}"
                if is_zh else
                "\\caption{\\textbf{Per-cell-line breakdown across all ten Tahoe-100M cancer cell lines (Dir-F1 / P@20).} The first eight lines evaluate 25 unseen drugs per training cell line (200 total); A549 (101) and HT-29 (99) are held-out cell lines.}"
            ),
            "\\label{tab:app_drug400_cl}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{llccccc}",
            "\\toprule",
            (
                "细胞系 & 评测类型 & STATE-DEHead & chemCPA & BioEmb-Ridge & Arc PIE & \\textbf{CellCodex} \\\\"
                if is_zh else
                "Cell Line & Setting & STATE-DEHead & chemCPA & BioEmb-Ridge & Arc PIE & \\textbf{CellCodex} \\\\"
            ),
            "\\midrule",
        ]
        for cl in cls_seen:
            best_f1 = max(ps["drug_unseen_200"][ak]["by_cl"][cl]["f1"] for ak, _ in arms)
            cells = []
            for ak, _ in arms:
                d = ps["drug_unseen_200"][ak]["by_cl"][cl]
                s_f1 = f"\\textbf{{{d['f1']:.1f}}}" if abs(d["f1"] - best_f1) < 1e-6 else f"{d['f1']:.1f}"
                cells.append(f"{s_f1} / {d['p20']:.0f}")
            tag = "训练系·未见药 (25)" if is_zh else "Seen CL $\\cdot$ Unseen Drug (25)"
            lines.append(f"{cl} & {tag} & " + " & ".join(cells) + " \\\\")
        lines.append("\\midrule")
        for cl in cls_unseen:
            best_f1 = max(ps["drug_ood_cl_200"][ak]["by_cl"][cl]["f1"] for ak, _ in arms)
            cells = []
            for ak, _ in arms:
                d = ps["drug_ood_cl_200"][ak]["by_cl"][cl]
                s_f1 = f"\\textbf{{{d['f1']:.1f}}}" if abs(d["f1"] - best_f1) < 1e-6 else f"{d['f1']:.1f}"
                cells.append(f"{s_f1} / {d['p20']:.0f}")
            cnt_n = 101 if cl == "A549" else 99
            tag = f"未见系 ({cnt_n})" if is_zh else f"Unseen CL ({cnt_n})"
            lines.append(f"\\rowcolor{{RowHighlight}} {cl} & {tag} & " + " & ".join(cells) + " \\\\")
        lines.extend(["\\bottomrule", "\\end{tabular}}", "\\end{table*}"])
        return "\n".join(lines)

    write_pair("tab_app_drug400_cl.tex", _make(False), _make(True))


def build_handbook_appendix_table(data: dict[str, Any]) -> None:
    hb = data["handbooks"]
    el = data["empirical_laws"]

    def _make(is_zh: bool) -> str:
        g, d = hb["gene"], hb["drug"]
        g_disc, g_div = el["gene_clean_discoveries"], el["gene_cross_cl_divergences"]
        d_sig, d_div = el["drug_clean_signatures"], el["drug_cl_divergences"]
        g_m_note = f"39 个分子机器专题（整合 {g_disc} 项训练发现与 {g_div} 项跨系反转）" if is_zh else f"39 molecular-machinery sections ({g_disc} discoveries, {g_div} cross-line reversals)"
        d_m_note = f"32 个药理机制专题（整合 {d_sig} 项药理特征与 {d_div} 项细胞系差异）" if is_zh else f"32 pharmacological sections ({d_sig} centered signatures, {d_div} line divergences)"
        g_u_note = f"未见细胞系提及次数 = {g['unseen_cl_mentions']}（RPE1 / Jurkat）" if is_zh else f"Unseen-CL mentions = {g['unseen_cl_mentions']} (RPE1 / Jurkat)"
        d_u_note = f"未见细胞系提及次数 = {d['unseen_cl_mentions']}（A549 / HT-29）" if is_zh else f"Unseen-CL mentions = {d['unseen_cl_mentions']} (A549 / HT-29)"
        lines = [
            "\\begin{table*}[ht!]",
            "\\centering",
            "\\small",
            "\\setlength{\\tabcolsep}{4.5pt}",
            (
                "\\caption{\\textbf{CellCodex 基因与药物分级参考手册结构汇总。}两本参考手册均仅基于训练集经迭代反思与全库扩展离线编撰而成，且不含任何未见测试细胞系的提及。}"
                if is_zh else
                "\\caption{\\textbf{Structure of the compiled genetic and chemical Reference Handbooks.} Both handbooks are compiled offline from training screens alone via iterative prediction--error reflection and full-corpus expansion, and contain zero mentions of the held-out test cell lines.}"
            ),
            "\\label{tab:app_handbook}",
            "\\resizebox{\\textwidth}{!}{%",
            "\\begin{tabular}{llrrrl}",
            "\\toprule",
            (
                "模态 & 卷次 & 小节数 & 总词数 & 节均词数（区间） & 内容范围 \\\\"
                if is_zh else
                "Modality & Volume & Sections & Words & Mean (Range) & Contents \\\\"
            ),
            "\\midrule",
            f"{'基因' if is_zh else 'Genetic'} & {'核心总纲 (Core)' if is_zh else 'Core Volume'} & 1 & {g['core_words']:,} & {g['core_words']:,} & {'10 个规范基因模块、响应规模校准与跨细胞系推理框架' if is_zh else '10 canonical [MOD-*] modules, scale calibration, cross-line reasoning'} \\\\",
            f"{'基因' if is_zh else 'Genetic'} & {'卷一：测序平台' if is_zh else 'Vol I: Assay Platforms'} & {g['volumes']['platform']['n_sections']} & {g['volumes']['platform']['total_words']:,} & {g['volumes']['platform']['mean_words']:,.0f} ({g['volumes']['platform']['min_words']:,}--{g['volumes']['platform']['max_words']:,}) & X-Atlas/Orion, Replogle--Nadig \\\\",
            f"{'基因' if is_zh else 'Genetic'} & {'卷二：训练细胞系' if is_zh else 'Vol II: Training Cell Lines'} & {g['volumes']['cell_line']['n_sections']} & {g['volumes']['cell_line']['total_words']:,} & {g['volumes']['cell_line']['mean_words']:,.0f} ({g['volumes']['cell_line']['min_words']:,}--{g['volumes']['cell_line']['max_words']:,}) & HCT116, HEK293T, HepG2, K562 \\\\",
            f"{'基因' if is_zh else 'Genetic'} & {'卷三：分子机制' if is_zh else 'Vol III: Mechanisms'} & {g['volumes']['mechanisms']['n_sections']} & {g['volumes']['mechanisms']['total_words']:,} & {g['volumes']['mechanisms']['mean_words']:,.0f} ({g['volumes']['mechanisms']['min_words']:,}--{g['volumes']['mechanisms']['max_words']:,}) & {g_m_note} \\\\",
            f"\\rowcolor{{RowHighlight}} \\textbf{{{'基因合计' if is_zh else 'Genetic Total'}}} & \\textbf{{{'分级参考手册' if is_zh else 'Reference Handbook'}}} & \\textbf{{{g['n_sections']}+1}} & \\textbf{{{g['total_words']:,}}} & -- & \\textbf{{{g_u_note}}} \\\\",
            "\\midrule",
            f"{'药物' if is_zh else 'Chemical'} & {'核心总纲 (Core)' if is_zh else 'Core Volume'} & 1 & {d['core_words']:,} & {d['core_words']:,} & {'25 个药理机制模块、2.24 倍同剂量一致性与谱系表达抑制规律' if is_zh else '25 mechanistic [DMOD-*] modules, 2.24x dose concordance, lineage-program suppression'} \\\\",
            f"{'药物' if is_zh else 'Chemical'} & {'卷一：测序平台' if is_zh else 'Vol I: Assay Platform'} & {d['volumes']['platform']['n_sections']} & {d['volumes']['platform']['total_words']:,} & {d['volumes']['platform']['mean_words']:,.0f} & {'Tahoe-100M（1,744 项实验，218 种药物）' if is_zh else 'Tahoe-100M (1,744 screens, 218 drugs)'} \\\\",
            f"{'药物' if is_zh else 'Chemical'} & {'卷二：训练细胞系' if is_zh else 'Vol II: Training Cell Lines'} & {d['volumes']['cell_line']['n_sections']} & {d['volumes']['cell_line']['total_words']:,} & {d['volumes']['cell_line']['mean_words']:,.0f} ({d['volumes']['cell_line']['min_words']:,}--{d['volumes']['cell_line']['max_words']:,}) & A-172, A498, BT-474, HCT15, HepG2/C3A, LOX-IMVI, PANC-1, SW480 \\\\",
            f"{'药物' if is_zh else 'Chemical'} & {'卷三：药理机制' if is_zh else 'Vol III: Pharmacology'} & {d['volumes']['mechanisms']['n_sections']} & {d['volumes']['mechanisms']['total_words']:,} & {d['volumes']['mechanisms']['mean_words']:,.0f} ({d['volumes']['mechanisms']['min_words']:,}--{d['volumes']['mechanisms']['max_words']:,}) & {d_m_note} \\\\",
            f"\\rowcolor{{RowHighlight}} \\textbf{{{'药物合计' if is_zh else 'Chemical Total'}}} & \\textbf{{{'分级参考手册' if is_zh else 'Reference Handbook'}}} & \\textbf{{{d['n_sections']}+1}} & \\textbf{{{d['total_words']:,}}} & -- & \\textbf{{{d_u_note}}} \\\\",
            "\\bottomrule",
            "\\end{tabular}}",
            "\\end{table*}",
        ]
        return "\n".join(lines)

    write_pair("tab_app_handbook.tex", _make(False), _make(True))


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    build_main_gene560_table(data)
    build_main_drug400_table(data)
    build_evolution_ablation_table(data)
    build_agent_telemetry_table(data)
    build_splits_appendix_table(data)
    build_gene560_suites_appendix_table(data)
    build_drug400_cl_appendix_table(data)
    build_handbook_appendix_table(data)
    print("All EN & ZH tables built cleanly.")


if __name__ == "__main__":
    main()
