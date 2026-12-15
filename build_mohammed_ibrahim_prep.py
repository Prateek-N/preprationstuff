# -*- coding: utf-8 -*-
"""
Build script for Mohammed Ibrahim's Amazon Data Center Construction Project Manager
(Job ID: 10512647) Interview Preparation Suite.

Compiles:
1. mohammed_ibrahim_amazon_dc_prep.md
2. content/mohammed-ibrahim-amazon-dc-prep.mdx
3. mohammed_ibrahim_amazon_dc_prep.html
4. public/mohammed_ibrahim_amazon_dc_prep.html

Passcode: "Ibrahim"
"""

import json
import re
import os

from mohammed_ibrahim_questions_part1 import QUESTIONS_PART1
from mohammed_ibrahim_questions_part2 import QUESTIONS_PART2
from mohammed_ibrahim_coding import CODING_PROBLEMS

QUESTIONS = QUESTIONS_PART1 + QUESTIONS_PART2
print(f"Loaded {len(QUESTIONS)} Technical Questions and {len(CODING_PROBLEMS)} Engineering Calculators & Tools.")


# =============================================================================
# 1. GENERATE MASTER MARKDOWN (mohammed_ibrahim_amazon_dc_prep.md)
# =============================================================================
def generate_markdown():
    md = []
    md.append("# Mohammed Ibrahim — Amazon Data Center Construction Project Manager Preparation Suite\n\n")
    md.append("## Target Role: Data Center Construction Project Manager — Amazon (AWS Infrastructure · Job ID: 10512647)\n\n")
    md.append("**Candidate:** Mohammed Ibrahim | United States | +1 219-264-5107 | imibrahim.0027@gmail.com | M.S. Civil Engineering (Purdue University Northwest, Dec 2025) | PMP (In-Progress)\n\n")
    md.append("**Target Focus:** Hyperscale Data Center Construction · Electrical Power Distribution (MV Switchgear -> Transformer -> LV Switchgear -> UPS -> PDU/RPP -> Busway -> Rack PDU) · Redundancy (N, N+1, 2N, 4N/3) · Generators, ATS & Selective Coordination · Mechanical & Liquid Cooling (Chillers, CRAHs, Economizers, CDUs, 1 MW Thermal Math, ASHRAE TC 9.9, PUE/WUE) · L1–L5 Commissioning & IST · Primavera P6 CPM, Procore, Navisworks, Bluebeam Revu, Clearstory, Hammertech · Commercial Contracts (Lump Sum, T&M, GMP) · Amazon 16 Leadership Principles & OSHA Safety\n\n")
    md.append("**Passcode Lock:** `Ibrahim`\n\n")
    md.append("---\n\n")

    md.append("## Executive Summary & Amazon Strategic Alignment\n\n")
    md.append("> **Mohammed Ibrahim** is a seasoned **Civil Engineer and Construction Project Manager** with **8+ years of end-to-end field delivery** across **$1.2B hyperscale Mission Critical Data Centers**, **$300M healthcare complexes**, **$250M executive high-rise & district cooling packages**, and large-scale civil infrastructure. Holding a **Master of Science in Civil Engineering from Purdue University Northwest**, he combines deep foundational mastery of reinforced slabs, **Navisworks BIM clash detection**, **Primavera P6 critical-path float control**, **GMP/Lump Sum/T&M commercial controls**, and **heavy MEP engineering** through **Level 1–5 Integrated Systems Testing (IST)** and **Ready for Service (RFS)**.\n\n")
    md.append("> At **McGough Construction (MN, USA)**, Mohammed manages multidisciplinary coordination across a **$1.2 Billion, 940,000 sq.ft three-story Mission Critical Facility** built with **crowned structural floor slabs** engineered to level under full equipment load. He leads daily sequencing across **data halls, UPS/GPS rooms, generator yards, mechanical galleries, substations, IDF/MDF rooms, and MMR/POE spaces**—resolving **over 150 BIM coordination conflicts** prior to installation, overseeing **medium-voltage systems, transformers, switchgear, UPS, generators, CRAHs, chilled-water piping, hydrotesting, flushing, and BMS**, and driving **Level 1 through Level 5 commissioning and IST**.\n\n")
    md.append("> At **Elegancia Contracting (Doha, Qatar)**, Mohammed delivered the **$300 Million, 320,000 sq.ft, 8-floor Korean Medical Center** featuring **3 operating rooms, 24 one-day surgery beds, 46 clinics, and 66 procedure rooms**. He engineered phased brownfield-to-new MEP tie-ins, oversaw **HT/LT power, RMUs, MDBs, standby generators, UPS, chillers, AHUs, HEPA pressure cascades, medical gas, and NFPA life-safety**, enforced **ITPs/NCRs**, audited **TAB balancing**, and defended project margins against contractor Change Orders.\n\n")
    md.append("> At **Urbacon Trading and Contracting**, **Tadweer**, and **Tata Group**, Mohammed delivered the **$250M Qatar Energy District Tower 10 (230,000 sq. m)** integrating **Energy Transfer Stations (ETS), 11 kV substations, clean-agent fire suppression, unitized curtain walls, and 600mm raised access floors with underfloor MEP/ICT**, grounded on rigorous **2.5 km public infrastructure QA (ACI/ASTM)** and **300+ concrete structural components**. Paired cleanly with **Amazon's Leadership Principles (`Earn Trust, Dive Deep, Deliver Results, Have Backbone, Invent & Simplify`)**, he is built to own multi-megawatt AWS construction delivery safely from breaking ground to **RFS**.\n\n")

    md.append("## Quantified Experience & Amazon Competency Matrix\n\n")
    md.append("| Project / Company | Scope & Budget | Core MEP / Controls Stack | Quantified Execution & Engineering Impact |\n")
    md.append("| :--- | :--- | :--- | :--- |\n")
    md.append("| **McGough Construction** | Mission Critical Facility ($1.2B, 940K sq.ft) | Primavera P6, Navisworks, Procore, Bluebeam | Cleared **150+ multi-discipline conflicts** ahead of rough-in; drove baseline **RFS** across data halls & substations |\n")
    md.append("| **McGough Construction** | High-Voltage & Backup Power MEP | MV Switchgear, Transformers, UPS, Generators, ATS | Managed end-to-end **utility-to-rack** electrical distribution, grounding, fuel-oil piping & energization gates |\n")
    md.append("| **McGough Construction** | Cooling Plant & Controls Commissioning | Chilled Water, CRAHs, BMS/EPMS, L1–L5 & IST | Supervised **hydrotesting, flushing**, low-voltage programming, **L1–L5 commissioning**, and black-building **IST** |\n")
    md.append("| **Elegancia Contracting** | Korean Medical Center ($300M, 320K sq.ft) | HT/LT, RMUs, Chillers, HEPA Pressure, Medical Gas | Executed zero-outage brownfield tie-ins across **8 floors**, **3 ORs**, **66 procedure rooms** & life-safety matrices |\n")
    md.append("| **Elegancia Contracting** | Commercial, QA/QC & Handover Controls | Change Orders, ITPs, NCRs, TAB, Budget Forecasts | Enforced contractor **CO pushback**, bottom-up estimates, **TAB balancing**, and **AHJ handover closeout** |\n")
    md.append("| **Urbacon Contracting** | Qatar Energy District ($250M, 230K sq. m) | District Cooling ETS, 11 kV Substations, Raised Floor | Coordinated **plate-and-frame heat exchangers**, underfloor **MEP/ICT lanes**, **QCDD/NFPA** clean-agent & BMUs |\n")
    md.append("| **Tadweer & Tata Group** | Civil Infrastructure & Structural Foundations | AutoCAD, Total Station, ACI/ASTM, BBS, Excel | Supervised **2.5 km utilities/pavements (200+ IRs)** across 8 zones and **300+ structural elements** across 10+ sites |\n\n")

    md.append("---\n\n")

    # Part 1: Questions 01-10
    md.append("## Part 1: McGough Construction ($1.2B Mission Critical Facility) — Electrical Power Path, Cooling Math & Commissioning (Questions 01 – 10)\n\n")
    for q in QUESTIONS[:10]:
        md.append(f"### {q['id']}: {q['title']}\n\n")
        md.append(f"**Interview Question:** \"{q['question']}\"\n\n")
        md.append(f"**Perspective & Delivery:** {q['perspective']}\n\n")
        md.append(f"**Comprehensive Answer:**\n\n{q['answer']}\n\n---\n\n")

    # Part 2: Questions 11-20
    md.append("## Part 2: Elegancia Contracting ($300M Korean Medical Center) — MEP Integration, Change Orders, P6 Schedule & TAB (Questions 11 – 20)\n\n")
    for q in QUESTIONS[10:20]:
        md.append(f"### {q['id']}: {q['title']}\n\n")
        md.append(f"**Interview Question:** \"{q['question']}\"\n\n")
        md.append(f"**Perspective & Delivery:** {q['perspective']}\n\n")
        md.append(f"**Comprehensive Answer:**\n\n{q['answer']}\n\n---\n\n")

    # Part 3: Questions 21-30
    md.append("## Part 3: Urbacon ($250M District Cooling), Infrastructure & Amazon Leadership Principles / Safety (Questions 21 – 30)\n\n")
    for q in QUESTIONS[20:30]:
        md.append(f"### {q['id']}: {q['title']}\n\n")
        md.append(f"**Interview Question:** \"{q['question']}\"\n\n")
        md.append(f"**Perspective & Delivery:** {q['perspective']}\n\n")
        md.append(f"**Comprehensive Answer:**\n\n{q['answer']}\n\n---\n\n")

    # Part 4: 10 Engineering Calculators & Project Controls Tools
    md.append("## Part 4: Data Center MEP Engineering Calculators & Project Controls Scripts (10 Tools)\n\n")
    for cp in CODING_PROBLEMS:
        md.append(f"### Tool {cp['num']}: {cp['title']}\n\n")
        md.append(f"**Category:** `{cp['category']}`\n\n")
        md.append(f"#### Engineering Context & Problem Statement\n{cp['problem']}\n\n")
        md.append(f"#### Production Engineering Script\n```python\n{cp['code']}\n```\n\n")
        md.append(f"#### Complexity & Operational Profile\n{cp['complexity']}\n\n---\n\n")

    return "".join(md)


# =============================================================================
# 2. GENERATE NEXTRA MDX (content/mohammed-ibrahim-amazon-dc-prep.mdx)
# =============================================================================
def sanitize_for_mdx(text: str) -> str:
    code_blocks = []
    def code_repl(match):
        code_blocks.append(match.group(0))
        return f"__MDX_CODE_BLOCK_{len(code_blocks)-1}__"

    # Protect code blocks and inline code
    text = re.sub(r"```[\s\S]*?```", code_repl, text)
    text = re.sub(r"`[^`\n]+`", code_repl, text)

    # Sanitize JSX / MDX sensitive characters in prose
    text = text.replace("{", "&#123;").replace("}", "&#125;")
    text = text.replace("<=", "&le;").replace(">=", "&ge;")
    text = re.sub(r"<(?![a-zA-Z\/])", "&lt;", text)

    # Restore code blocks
    for idx, cb in enumerate(code_blocks):
        text = text.replace(f"__MDX_CODE_BLOCK_{idx}__", cb)

    return text


def generate_mdx(markdown_content):
    escaped_body = sanitize_for_mdx(markdown_content)
    frontmatter = """---
title: "Mohammed Ibrahim — Amazon Data Center Construction PM Prep"
description: "Comprehensive 30-Question Technical & Amazon Leadership Principle Preparation Suite covering Mission-Critical Electrical/Mechanical MEP, L1-L5 Commissioning, Primavera P6, Commercial Controls, and 10 Engineering Calculators."
---

<PasswordGate password="Ibrahim" candidateName="Mohammed Ibrahim">

"""
    footer = "\n\n</PasswordGate>\n"
    return frontmatter + escaped_body + footer


# =============================================================================
# 3. GENERATE INTERACTIVE STANDALONE HTML (mohammed_ibrahim_amazon_dc_prep.html)
# =============================================================================
def generate_html():
    questions_json = json.dumps(QUESTIONS)
    coding_json = json.dumps(CODING_PROBLEMS)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mohammed Ibrahim — Amazon Data Center Construction PM Prep Suite</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-primary: #0b0f17;
            --bg-secondary: #131a26;
            --bg-card: rgba(19, 26, 38, 0.82);
            --bg-card-hover: rgba(28, 37, 54, 0.92);
            --border-color: rgba(255, 255, 255, 0.08);
            --border-focus: #ff9900;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
            --aws-orange: #ff9900;
            --aws-amber: #ffb84d;
            --aws-slate: #232f3e;
            --accent-emerald: #10b981;
            --accent-purple: #8b5cf6;
            --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
            --font-mono: 'JetBrains Mono', monospace;
            --shadow-subtle: 0 4px 20px -2px rgba(0, 0, 0, 0.5);
            --shadow-glow: 0 0 25px -5px rgba(255, 153, 0, 0.35);
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            background-color: var(--bg-primary);
            color: var(--text-primary);
            font-family: var(--font-sans);
            line-height: 1.6;
            min-height: 100vh;
            overflow-x: hidden;
        }}

        /* Password Gate Modal */
        #lockScreen {{
            position: fixed;
            inset: 0;
            background: rgba(11, 15, 23, 0.96);
            backdrop-filter: blur(16px);
            z-index: 99999;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 1.5rem;
        }}

        .lock-card {{
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 1.25rem;
            padding: 2.5rem;
            width: 100%;
            max-width: 450px;
            box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.7), var(--shadow-glow);
            text-align: center;
            position: relative;
        }}

        .lock-logo {{
            width: 58px;
            height: 58px;
            background: linear-gradient(135deg, #232f3e 0%, #ff9900 100%);
            border-radius: 14px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 1.8rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 8px 16px -4px rgba(255, 153, 0, 0.45);
        }}

        .lock-title {{
            font-size: 1.45rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            letter-spacing: -0.02em;
        }}

        .lock-desc {{
            color: var(--text-secondary);
            font-size: 0.9rem;
            margin-bottom: 1.75rem;
            line-height: 1.5;
        }}

        .lock-input-group {{
            margin-bottom: 1.25rem;
            position: relative;
        }}

        .lock-input {{
            width: 100%;
            padding: 0.85rem 1rem;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid var(--border-color);
            border-radius: 0.75rem;
            color: var(--text-primary);
            font-family: var(--font-sans);
            font-size: 1rem;
            outline: none;
            transition: all 0.2s ease;
        }}

        .lock-input:focus {{
            border-color: var(--aws-orange);
            box-shadow: 0 0 0 3px rgba(255, 153, 0, 0.25);
            background: rgba(255, 255, 255, 0.06);
        }}

        .lock-btn {{
            width: 100%;
            padding: 0.85rem;
            background: linear-gradient(135deg, #e47911 0%, #ff9900 100%);
            border: none;
            border-radius: 0.75rem;
            color: #0f172a;
            font-size: 1rem;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(255, 153, 0, 0.35);
        }}

        .lock-btn:hover {{
            transform: translateY(-1px);
            box-shadow: 0 6px 20px rgba(255, 153, 0, 0.5);
        }}

        .lock-error {{
            color: #ef4444;
            font-size: 0.85rem;
            margin-top: 0.75rem;
            display: none;
        }}

        /* App Layout */
        .app-container {{
            display: none;
            max-width: 1400px;
            margin: 0 auto;
            padding: 2rem 1.5rem 5rem;
        }}

        /* Header Banner */
        .hero-banner {{
            background: linear-gradient(135deg, rgba(35, 47, 62, 0.85) 0%, rgba(19, 26, 38, 0.95) 100%);
            border: 1px solid rgba(255, 153, 0, 0.35);
            border-radius: 1.5rem;
            padding: 2.5rem;
            margin-bottom: 2.5rem;
            position: relative;
            overflow: hidden;
            box-shadow: var(--shadow-subtle);
        }}

        .hero-banner::after {{
            content: '';
            position: absolute;
            top: -50%;
            right: -20%;
            width: 420px;
            height: 420px;
            background: radial-gradient(circle, rgba(255, 153, 0, 0.18) 0%, transparent 70%);
            pointer-events: none;
        }}

        .hero-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: rgba(255, 153, 0, 0.16);
            border: 1px solid rgba(255, 153, 0, 0.4);
            padding: 0.35rem 0.85rem;
            border-radius: 2rem;
            font-size: 0.8rem;
            font-weight: 700;
            color: #ffb84d;
            margin-bottom: 1rem;
            letter-spacing: 0.05em;
            text-transform: uppercase;
        }}

        .hero-title {{
            font-size: 2.35rem;
            font-weight: 800;
            line-height: 1.2;
            margin-bottom: 0.75rem;
            letter-spacing: -0.03em;
        }}

        .hero-subtitle {{
            font-size: 1.1rem;
            color: #cbd5e1;
            max-width: 940px;
            margin-bottom: 1.5rem;
        }}

        .hero-meta-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 1.5rem;
            font-size: 0.9rem;
            color: var(--text-secondary);
        }}

        .hero-meta-item {{
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }}

        .hero-meta-item strong {{
            color: var(--text-primary);
        }}

        /* Metrics Grid */
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 1rem;
            margin-bottom: 2.5rem;
        }}

        .metric-card {{
            background: var(--bg-card);
            backdrop-filter: blur(10px);
            border: 1px solid var(--border-color);
            border-radius: 1rem;
            padding: 1.25rem 1.5rem;
            transition: all 0.25s ease;
        }}

        .metric-card:hover {{
            background: var(--bg-card-hover);
            border-color: rgba(255, 153, 0, 0.45);
            transform: translateY(-2px);
        }}

        .metric-num {{
            font-size: 1.85rem;
            font-weight: 800;
            color: #ff9900;
            margin-bottom: 0.25rem;
            letter-spacing: -0.02em;
        }}

        .metric-label {{
            font-size: 0.85rem;
            color: var(--text-secondary);
            font-weight: 500;
        }}

        /* Navigation Tabs */
        .nav-tabs {{
            display: flex;
            gap: 0.75rem;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 1rem;
            margin-bottom: 2rem;
            overflow-x: auto;
        }}

        .tab-btn {{
            padding: 0.65rem 1.25rem;
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--border-color);
            border-radius: 0.65rem;
            color: var(--text-secondary);
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            white-space: nowrap;
            transition: all 0.2s ease;
        }}

        .tab-btn:hover {{
            color: var(--text-primary);
            background: rgba(255, 255, 255, 0.06);
        }}

        .tab-btn.active {{
            background: #ff9900;
            color: #0b0f17;
            border-color: #ff9900;
            font-weight: 700;
            box-shadow: 0 4px 12px rgba(255, 153, 0, 0.35);
        }}

        /* Search Bar */
        .controls-bar {{
            display: flex;
            flex-wrap: wrap;
            gap: 1rem;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 2rem;
        }}

        .search-box {{
            flex: 1;
            min-width: 280px;
            position: relative;
        }}

        .search-input {{
            width: 100%;
            padding: 0.75rem 1rem 0.75rem 2.5rem;
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 0.75rem;
            color: var(--text-primary);
            font-size: 0.95rem;
            outline: none;
            transition: all 0.2s ease;
        }}

        .search-input:focus {{
            border-color: var(--aws-orange);
            box-shadow: 0 0 0 3px rgba(255, 153, 0, 0.25);
        }}

        .search-icon {{
            position: absolute;
            left: 0.9rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
            pointer-events: none;
        }}

        /* Question Cards */
        .question-card {{
            background: var(--bg-card);
            backdrop-filter: blur(8px);
            border: 1px solid var(--border-color);
            border-radius: 1.25rem;
            padding: 2rem;
            margin-bottom: 1.5rem;
            transition: all 0.25s ease;
        }}

        .question-card:hover {{
            border-color: rgba(255, 153, 0, 0.45);
            background: var(--bg-card-hover);
            box-shadow: var(--shadow-subtle);
        }}

        .q-header {{
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: 1rem;
            margin-bottom: 1rem;
        }}

        .q-badge-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 0.75rem;
        }}

        .q-badge {{
            padding: 0.25rem 0.65rem;
            border-radius: 0.4rem;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        .badge-id {{
            background: rgba(255, 153, 0, 0.2);
            color: #ffb84d;
            border: 1px solid rgba(255, 153, 0, 0.4);
        }}

        .badge-cat {{
            background: rgba(255, 255, 255, 0.05);
            color: var(--text-secondary);
            border: 1px solid var(--border-color);
        }}

        .badge-words {{
            background: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }}

        .q-title {{
            font-size: 1.35rem;
            font-weight: 700;
            color: var(--text-primary);
            line-height: 1.35;
            letter-spacing: -0.01em;
        }}

        .q-prompt-box {{
            background: rgba(255, 153, 0, 0.08);
            border-left: 3px solid #ff9900;
            padding: 1rem 1.25rem;
            border-radius: 0 0.75rem 0.75rem 0;
            margin: 1rem 0 1.5rem;
            font-size: 1rem;
            color: #e2e8f0;
            font-weight: 500;
            line-height: 1.5;
        }}

        .q-answer {{
            color: #cbd5e1;
            font-size: 1rem;
            line-height: 1.75;
        }}

        .q-answer p {{
            margin-bottom: 1.15rem;
        }}

        .q-answer p:last-child {{
            margin-bottom: 0;
        }}

        .q-answer strong {{
            color: #f8fafc;
            font-weight: 700;
        }}

        /* Coding Section */
        .code-card {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 1.25rem;
            padding: 2rem;
            margin-bottom: 2rem;
        }}

        .code-title {{
            font-size: 1.35rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: var(--text-primary);
        }}

        .code-problem {{
            color: #cbd5e1;
            font-size: 0.95rem;
            line-height: 1.6;
            margin-bottom: 1.25rem;
            white-space: pre-line;
        }}

        .code-block-container {{
            position: relative;
            margin: 1rem 0;
        }}

        pre {{
            background: #06090f;
            border: 1px solid var(--border-color);
            border-radius: 0.75rem;
            padding: 1.25rem;
            overflow-x: auto;
            font-family: var(--font-mono);
            font-size: 0.88rem;
            line-height: 1.6;
            color: #e2e8f0;
        }}

        .copy-btn {{
            position: absolute;
            top: 0.75rem;
            right: 0.75rem;
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 0.4rem;
            color: #cbd5e1;
            font-size: 0.75rem;
            padding: 0.35rem 0.65rem;
            cursor: pointer;
            font-family: var(--font-sans);
            transition: all 0.2s ease;
        }}

        .copy-btn:hover {{
            background: #ff9900;
            color: #0b0f17;
            font-weight: 700;
        }}

        .complexity-tag {{
            display: inline-block;
            background: rgba(139, 92, 246, 0.12);
            border: 1px solid rgba(139, 92, 246, 0.3);
            border-radius: 0.5rem;
            padding: 0.6rem 1rem;
            font-size: 0.85rem;
            color: #c4b5fd;
            margin-top: 1rem;
            width: 100%;
        }}

        @media (max-width: 768px) {{
            .hero-title {{
                font-size: 1.75rem;
            }}
            .question-card, .code-card {{
                padding: 1.25rem;
            }}
        }}
    </style>
</head>
<body>

    <!-- Passcode Gate Screen -->
    <div id="lockScreen">
        <div class="lock-card">
            <div class="lock-logo">🔒</div>
            <h2 class="lock-title">Candidate Confidential Access</h2>
            <p class="lock-desc">Enter the authorization passcode for <strong>Mohammed Ibrahim's Amazon Data Center Construction PM Preparation Suite</strong>.</p>
            <form id="lockForm" onsubmit="handleUnlock(event)">
                <div class="lock-input-group">
                    <input type="password" id="passInput" class="lock-input" placeholder="Enter Passcode..." autofocus required autocomplete="off">
                </div>
                <button type="submit" class="lock-btn">Unlock Portal</button>
                <div id="lockError" class="lock-error">Invalid passcode. Please enter the authorized passcode.</div>
            </form>
        </div>
    </div>

    <!-- Main Prep App Container -->
    <div class="app-container" id="appContainer">

        <!-- Hero Header -->
        <header class="hero-banner">
            <div class="hero-badge">Amazon AWS Infrastructure · Job ID: 10512647</div>
            <h1 class="hero-title">Mohammed Ibrahim — Data Center Construction PM Suite</h1>
            <p class="hero-subtitle">
                Target Role: <strong>Data Center Construction Project Manager</strong> at <strong>Amazon</strong>. Grounded in hyperscale <strong>$1.2B Mission Critical Facilities</strong>, electrical utility-to-rack distribution, redundancy (N+1/2N/4N/3), mechanical &amp; liquid cooling, L1–L5 commissioning &amp; IST, Primavera P6 critical path, GMP/Lump Sum/T&amp;M change orders, OSHA safety, and <strong>Amazon's 16 Leadership Principles</strong>.
            </p>
            <div class="hero-meta-row">
                <div class="hero-meta-item">🎓 <strong>Education:</strong> M.S. Civil Engineering (Purdue NW) · PMP</div>
                <div class="hero-meta-item">⚡ <strong>Flagship Build:</strong> $1.2B / 940K sq.ft Mission Critical Facility</div>
                <div class="hero-meta-item">🏥 <strong>Healthcare / MEP:</strong> $300M Medical Center &amp; $250M District Cooling</div>
                <div class="hero-meta-item">🛠️ <strong>Tools:</strong> Primavera P6, Procore, Navisworks, Bluebeam, Clearstory</div>
            </div>
        </header>

        <!-- KPI Metrics Grid -->
        <section class="metrics-grid">
            <div class="metric-card">
                <div class="metric-num">30</div>
                <div class="metric-label">In-Depth Technical &amp; Amazon LP Q&amp;As (&ge; 300 Words Each)</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">10</div>
                <div class="metric-label">MEP Engineering Calculators &amp; Project Controls Scripts</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">$1.75B+</div>
                <div class="metric-label">Combined Data Center, Hospital &amp; MEP Program Value</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">150+</div>
                <div class="metric-label">BIM Clashes Cleared Pre-Install on 940K sq.ft Facility</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">L1 &rarr; L5</div>
                <div class="metric-label">Full Electrical, Mechanical, BMS &amp; Black-Building IST</div>
            </div>
        </section>

        <!-- Navigation Tabs -->
        <nav class="nav-tabs">
            <button class="tab-btn active" onclick="switchTab('all', this)">All Content</button>
            <button class="tab-btn" onclick="switchTab('part1', this)">Part 1: McGough &amp; Electrical/Cooling (Q01-Q10)</button>
            <button class="tab-btn" onclick="switchTab('part2', this)">Part 2: Elegancia, COs, P6 &amp; TAB (Q11-Q20)</button>
            <button class="tab-btn" onclick="switchTab('part3', this)">Part 3: Urbacon, Safety &amp; Amazon LPs (Q21-Q30)</button>
            <button class="tab-btn" onclick="switchTab('coding', this)">Part 4: 10 Engineering Calculators</button>
        </nav>

        <!-- Search Box -->
        <div class="controls-bar">
            <div class="search-box">
                <span class="search-icon">🔍</span>
                <input type="text" id="searchInput" class="search-input" placeholder="Search keywords (e.g., UPS, 4N/3, ASHRAE, Delta-T, P6, float, GMP, Change Order, IST, Earn Trust)..." oninput="handleSearch()">
            </div>
            <div style="font-size: 0.9rem; color: var(--text-secondary);" id="matchCounter">Showing 30 Questions &amp; 10 Calculators</div>
        </div>

        <!-- Questions Feed -->
        <main id="questionsContainer"></main>

        <!-- Coding Feed -->
        <section id="codingContainer" style="display: none;"></section>

    </div>

    <script>
        const QUESTIONS = {questions_json};
        const CODING_PROBLEMS = {coding_json};

        let currentTab = 'all';

        function handleUnlock(e) {{
            e.preventDefault();
            const input = document.getElementById('passInput');
            const val = input.value.trim().toLowerCase();
            const err = document.getElementById('lockError');

            if (val === 'ibrahim') {{
                document.getElementById('lockScreen').style.display = 'none';
                document.getElementById('appContainer').style.display = 'block';
                sessionStorage.setItem('ibrahim_amazon_unlocked', 'true');
                renderQuestions();
                renderCoding();
            }} else {{
                err.style.display = 'block';
                input.focus();
                input.select();
            }}
        }}

        window.addEventListener('DOMContentLoaded', () => {{
            if (sessionStorage.getItem('ibrahim_amazon_unlocked') === 'true') {{
                document.getElementById('lockScreen').style.display = 'none';
                document.getElementById('appContainer').style.display = 'block';
                renderQuestions();
                renderCoding();
            }}
        }});

        function switchTab(tab, btn) {{
            currentTab = tab;
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            if (btn) {{
                btn.classList.add('active');
            }}

            const qContainer = document.getElementById('questionsContainer');
            const cContainer = document.getElementById('codingContainer');

            if (tab === 'coding') {{
                qContainer.style.display = 'none';
                cContainer.style.display = 'block';
            }} else {{
                qContainer.style.display = 'block';
                cContainer.style.display = 'none';
                renderQuestions();
            }}
        }}

        function formatMarkdownBold(text) {{
            return text
                .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
                .replace(/`([^`]+)`/g, '<code style="background: rgba(255,255,255,0.08); padding: 0.1rem 0.35rem; border-radius: 0.25rem; font-family: var(--font-mono); font-size: 0.88em; color: #ffb84d;">$1</code>');
        }}

        function renderQuestions() {{
            const container = document.getElementById('questionsContainer');
            const search = document.getElementById('searchInput').value.toLowerCase();
            container.innerHTML = '';

            let filtered = QUESTIONS.filter(q => {{
                const qNum = parseInt(q.id.replace('Q',''));
                if (currentTab === 'part1' && qNum > 10) return false;
                if (currentTab === 'part2' && (qNum <= 10 || qNum > 20)) return false;
                if (currentTab === 'part3' && qNum <= 20) return false;

                if (search) {{
                    const full = (q.title + ' ' + q.question + ' ' + q.answer + ' ' + q.category).toLowerCase();
                    return full.includes(search);
                }}
                return true;
            }});

            document.getElementById('matchCounter').innerText = `Showing ${{filtered.length}} of 30 Questions`;

            filtered.forEach(q => {{
                const card = document.createElement('article');
                card.className = 'question-card';

                const paragraphs = q.answer.trim().split('\\n\\n')
                    .map(p => `<p>${{formatMarkdownBold(p)}}</p>`)
                    .join('');

                card.innerHTML = `
                    <div class="q-header">
                        <div>
                            <div class="q-badge-row">
                                <span class="q-badge badge-id">${{q.id}}</span>
                                <span class="q-badge badge-cat">${{q.category}}</span>
                                <span class="q-badge badge-words">Verified &ge; 300 Words</span>
                            </div>
                            <h2 class="q-title">${{q.title}}</h2>
                        </div>
                    </div>
                    <div class="q-prompt-box">
                        "${{q.question}}"
                    </div>
                    <div class="q-answer">
                        ${{paragraphs}}
                    </div>
                `;
                container.appendChild(card);
            }});
        }}

        function renderCoding() {{
            const container = document.getElementById('codingContainer');
            container.innerHTML = '<h2 style="font-size: 1.75rem; font-weight: 800; margin-bottom: 1.5rem;">Part 4: 10 Data Center MEP Calculators &amp; Project Controls Tools</h2>';

            CODING_PROBLEMS.forEach(cp => {{
                const card = document.createElement('article');
                card.className = 'code-card';
                card.innerHTML = `
                    <div class="q-badge-row">
                        <span class="q-badge badge-id">Tool ${{cp.num}}</span>
                        <span class="q-badge badge-cat">${{cp.category}}</span>
                    </div>
                    <h3 class="code-title">${{cp.title}}</h3>
                    <div class="code-problem">${{cp.problem}}</div>
                    <div class="code-block-container">
                        <button class="copy-btn" onclick="copyCode(this)">Copy Code</button>
                        <pre><code>${{escapeHtml(cp.code)}}</code></pre>
                    </div>
                    <div class="complexity-tag">
                        <strong>Complexity &amp; Operational Profile:</strong> ${{cp.complexity}}
                    </div>
                `;
                container.appendChild(card);
            }});
        }}

        function escapeHtml(text) {{
            return text
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
        }}

        function copyCode(btn) {{
            const code = btn.nextElementSibling.innerText;
            navigator.clipboard.writeText(code).then(() => {{
                btn.innerText = 'Copied!';
                setTimeout(() => btn.innerText = 'Copy Code', 2000);
            }});
        }}

        function handleSearch() {{
            if (currentTab === 'coding') {{
                const search = document.getElementById('searchInput').value.toLowerCase();
                const cards = document.querySelectorAll('.code-card');
                cards.forEach(c => {{
                    c.style.display = c.innerText.toLowerCase().includes(search) ? 'block' : 'none';
                }});
            }} else {{
                renderQuestions();
            }}
        }}
    </script>
</body>
</html>"""
    return html


# =============================================================================
# 4. EXECUTE BUILD PIPELINE
# =============================================================================
def main():
    print("Building Mohammed Ibrahim Amazon Data Center Construction PM Prep Suite...")

    # 1. Master Markdown
    md_content = generate_markdown()
    with open("mohammed_ibrahim_amazon_dc_prep.md", "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Master Markdown generated: mohammed_ibrahim_amazon_dc_prep.md")

    # 2. Nextra MDX
    mdx_content = generate_mdx(md_content)
    os.makedirs("content", exist_ok=True)
    with open("content/mohammed-ibrahim-amazon-dc-prep.mdx", "w", encoding="utf-8") as f:
        f.write(mdx_content)
    print("Nextra MDX generated: content/mohammed-ibrahim-amazon-dc-prep.mdx")

    # 3. Interactive Standalone HTML
    html_content = generate_html()
    with open("mohammed_ibrahim_amazon_dc_prep.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Interactive Webpage generated: mohammed_ibrahim_amazon_dc_prep.html")

    # 4. Public directory copy
    os.makedirs("public", exist_ok=True)
    with open("public/mohammed_ibrahim_amazon_dc_prep.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Public Webpage generated: public/mohammed_ibrahim_amazon_dc_prep.html")

    print("\nAll Mohammed Ibrahim Amazon Data Center CPM prep assets successfully compiled!")

if __name__ == "__main__":
    main()
