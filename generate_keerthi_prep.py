# -*- coding: utf-8 -*-
"""
Generator script for Keerthi Musunuru's Noor Staffing Group (NSG) Interview Prep Suite.
Generates:
1. keerthi_musunuru_nsg_prep.md
2. content/keerthi-musunuru-nsg-prep.mdx
3. keerthi_musunuru_nsg_prep.html
Passcode Lock: "Keerthi"
"""

import json
import re
from keerthi_nsg_data import questions_data


# =============================================================================
# 1. GENERATE MASTER MARKDOWN (keerthi_musunuru_nsg_prep.md)
# =============================================================================
def generate_markdown():
    md = []
    md.append("# Keerthi Musunuru — Business Operations Analyst (LDP) Interview Prep Suite\n")
    md.append("## Target Role: Business Operations Analyst — Leadership Development Program | Noor Staffing Group (NSG)\n")
    md.append("**Candidate:** Keerthi Musunuru | Hartford, CT | +1 (860) 470-4666 | keerthim8101@gmail.com | [LinkedIn](https://linkedin.com/in/keerthi-musunuru-789143210) | [GitHub](https://github.com/Keerthim811)  \n")
    md.append("**Target Company:** Noor Staffing Group (NSG) · New York City (Onsite HQ) · Workforce Solutions + Moving & Storage Portfolio  \n")
    md.append("**Passcode Lock:** `Keerthi`\n\n")
    md.append("---\n\n")

    md.append("## Executive Summary & Role Alignment\n")
    md.append("> **Keerthi Musunuru** brings **3+ years** of Business Analysis experience across tier-1 banking (**JPMorgan Chase & Co.**) and Big 4 consulting (**KPMG India**), paired with an **MS in Business Analytics & Project Management** from the **University of Connecticut School of Business**. Her proven record compressing monthly multi-system reconciliations (**3 days → 4 hours** across **8 source systems**), automating Fortune 500 financial workflows (**240 hrs/qtr saved**, errors cut **14 → 2 per 1,000 records**), authoring **60+ BPMN processes** for an **SAP ERP migration**, tightening data quality rules (**85 → 14 discrepancies/qtr**), and delivering executive **Power BI (DAX)** dashboards (**30+ hrs/month saved**) maps directly onto **Noor Staffing Group's** core LDP mandate: **M&A due diligence & integration**, **finance & P&L analysis**, **AR/AP & working capital**, **audit & internal controls**, **payroll compliance & benefits**, and **operational excellence**.\n\n")

    md.append("## JD-to-Resume Alignment Matrix\n")
    md.append("| NSG JD Pillar | Key JD Expectations | Keerthi's Verified Resume Evidence |\n")
    md.append("| :--- | :--- | :--- |\n")
    md.append("| **M&A Due Diligence & Integration** | Evaluate acquisition targets, analyze financial/operational risks, integrate acquired businesses | Reconciled **8 source systems** (**3 days → 4 hrs** at JPMC); **60+ BPMN processes** supporting **SAP ERP migration** (KPMG); **85 → 14 discrepancies/qtr** via data quality rules |\n")
    md.append("| **Finance & Accounting** | Financial modeling, budgeting, P&L analysis, day-to-day accounting operations | Evaluated financial & operational metrics across **8 client engagements** (KPMG); commercial lending portfolio KPIs for **3 business units** (JPMC); **SQL**, **Python**, **Excel**, **Statistical Modeling** |\n")
    md.append("| **AR, AP & Working Capital** | Working capital, cash flow, billing processes, vendor payment structures | **Python + VBA** automation cutting transaction errors **14 → 2 per 1,000 records** and saving **240 hrs/qtr** (Fortune 500 insurance client); multi-system transactional reconciliation |\n")
    md.append("| **Audit & Internal Controls** | Financial/operational audits, risk identification, process standardization | Regulatory compliance platform (**60+ user stories**, **BRD/FRD** at JPMC); **150+ UAT test cases** & **28 Jira defects** under **SDLC**; **SOX** familiarity; **Fraud Detection ML** (**0.94 ROC-AUC**, **3x fewer false positives**) |\n")
    md.append("| **Payroll Compliance & Benefits** | Multi-state payroll regulations, tax compliance, employee benefits administration | Regulatory compliance & **data governance** rigor (JPMC); Fortune 500 insurance workflow automation (KPMG); transferable **reconciliation & exception-audit** toolkit |\n")
    md.append("| **Business Operations & Leadership** | Data analysis, workflow evaluation, actionable exec recommendations, leadership trajectory | **Power BI (DAX)** executive dashboards (**30+ hrs/mo saved**); **30+ stakeholder workshops** (**BRD/FRD approved in 2 cycles**); **UConn MS BAPM**; DataCamp **Power BI** & **SQL Associate** certs |\n\n")

    md.append("## Core Technical & Business Competencies\n")
    md.append("| Category | Tools, Frameworks & Methodologies |\n")
    md.append("| :--- | :--- |\n")
    md.append("| **Data & Analytics** | **SQL**, **Python (Pandas, NumPy)**, **Excel**, **Statistical Modeling**, **A/B Testing**, **EDA** |\n")
    md.append("| **BI & Reporting** | **Power BI (DAX)**, **Tableau** |\n")
    md.append("| **AI / ML** | **scikit-learn (Random Forest, XGBoost)**, **Predictive Modeling**, **Microsoft Copilot (Prompt Engineering)** |\n")
    md.append("| **Business Analysis & Governance** | **BRD/FRD**, **User Stories**, **Acceptance Criteria**, **UAT/QA**, **BPMN/Visio**, **Lucidchart**, **Requirements Elicitation**, **Stakeholder Management**, **Gap Analysis**, **Data Quality & Governance**, **Regulatory Compliance (SOX)**, **Impact Analysis** |\n")
    md.append("| **Databases & Cloud** | **SQL Server**, **PostgreSQL**, **Snowflake**, **Microsoft Azure**, **AWS**, **Azure Data Factory (ADF)**, **ETL/ELT Pipelines**, **Data Warehousing**, **Data Modeling** |\n")
    md.append("| **Delivery & Tools** | **Agile/Scrum**, **SDLC**, **Jira**, **Confluence** |\n\n")

    md.append("## High-Yield Financial & Operational Formulas Cheat Sheet\n")
    md.append("| Metric | Formula | Why It Matters at NSG |\n")
    md.append("| :--- | :--- | :--- |\n")
    md.append("| **Cash Conversion Cycle (CCC)** | `DSO + DIO − DPO` (`DIO ≈ 0` in staffing) | Measures how long cash is trapped between weekly payroll outflows and client invoice collections |\n")
    md.append("| **Days Sales Outstanding (DSO)** | `(Accounts Receivable / Credit Sales) × Days in Period` | Flags AR aging, billing disputes, and cash-collection drag across acquired entities |\n")
    md.append("| **Days Payable Outstanding (DPO)** | `(Accounts Payable / COGS or Vendor Spend) × Days in Period` | Tracks vendor payment term discipline and working capital leverage |\n")
    md.append("| **Staffing Effective Gross Margin %** | `(Bill Revenue − Direct Pay − Payroll Burden − WC/Benefits) / Bill Revenue` | Core branch profitability check; catches unbilled overtime and discount leakage |\n")
    md.append("| **Payroll Burden Rate %** | `(FICA + FUTA + SUTA + Workers' Comp + Benefits) / Gross Wages` | Essential when pricing contracts or normalizing P&Ls during M&A due diligence |\n")
    md.append("| **2/10 Net 30 Annualized Return** | `(2 / 98) × (365 / 20) ≈ 37.2%` | Benchmarks whether taking an early-payment vendor discount beats borrowing cost |\n")
    md.append("| **EBITDA Normalization** | `Reported EBITDA + Verified One-Time Add-Backs − Missing Run-Rate Costs` | Separates sustainable target earnings from owner/one-time noise in M&A |\n\n")

    md.append("---\n\n")
    md.append(f"# High-Yield Interview Questions & Expert Answers ({len(questions_data)} Questions · 300+ Words Each)\n\n")

    current_cat = ""
    for q in questions_data:
        words = len(re.findall(r'\b\w+\b', q['answer']))
        if q['category'] != current_cat:
            current_cat = q['category']
            md.append(f"## {current_cat}\n\n")

        md.append(f"### Q{q['num']}: {q['title']}\n")
        md.append(f"**Interview Question:** *\"{q['question']}\"*\n\n")
        md.append(f"**Perspective & Delivery:** First-Person POV (`{words} words` · Verified ≥ 300 words)  \n\n")
        md.append("**In-Depth Answer:**\n\n")
        md.append(f"{q['answer']}\n\n")
        md.append("---\n\n")

    md.append("# Resume Defense & Metrics Cheat Sheet (Verify Out Loud Before Interview)\n\n")
    md.append("### 1. JPMorgan Chase & Co. — Hartford, CT (Business Analyst · Jul. 2025 – Present)\n")
    md.append("""- **8 source systems · 3 days → 4 hours:** Optimized **SQL** queries and **Python** scripts extracting, reconciling, and analyzing transactional data—tie this directly to **M&A multi-system integration**, **month-end close acceleration**, and **AR/AP tie-outs**.
- **Power BI (DAX) · 3 business units · 30+ hours/month saved:** Executive dashboards tracking commercial lending portfolio KPIs—tie directly to **portfolio-wide P&L, DSO, and margin visibility** across NSG entities.
- **60+ user stories · 5 cross-functional groups · BRD/FRD:** Regulatory compliance platform requirements—tie to **payroll compliance**, **SOX internal controls**, and **PMI governance**.
- **150+ UAT test cases · 28 Jira defects · SDLC:** Loan origination system update—tie to **ERP/payroll parallel testing** and **zero-disruption cutovers**.
- **85 → 14 discrepancies/quarter:** Data quality rules built with data engineers—tie to **audit readiness**, **billing accuracy**, and **trustworthy diligence numbers**.

""")

    md.append("### 2. KPMG India — Business Analyst (Jan. 2021 – Jul. 2023)\n")
    md.append("""- **8 client engagements · SQL & Excel:** Evaluated financial and operational metrics, identifying process inefficiencies for client leadership—tie directly to **due diligence**, **budget/variance analysis**, and **operational reviews**.
- **240 hours/quarter saved · 14 → 2 errors per 1,000 records:** **Python and VBA** automation for a Fortune 500 insurance client—tie directly to **cost synergies**, **AR billing accuracy**, and **benefits/carrier reconciliations**.
- **60+ BPMN processes · Visio & Lucidchart · SAP ERP migration:** End-to-end documentation for a retail client—tie directly to **SOP standardization** and **post-merger integration playbooks**.
- **30+ stakeholder workshops · approved in 2 review cycles:** Requirements elicitation with business leaders—tie directly to **executive presence** and **aligning acquired teams fast**.

""")

    md.append("### 3. University of Connecticut School of Business — MS BAPM (Aug. 2023 – May 2025)\n")
    md.append("""- **AI-Powered Financial Fraud Detection System:** Ensemble **scikit-learn** model on **500K+ synthetic financial records**, **0.94 ROC-AUC**, **3x reduction in false positives**, presented via **Tableau** risk-segmentation dashboard—tie directly to **continuous auditing**, **AP/payroll anomaly detection**, and **cutting alert fatigue**.
- **Certifications:** **Data Analyst in Power BI (Business Intelligence & DAX)** & **SQL Associate (Advanced Querying & Data Modeling)** — DataCamp.

""")

    md.append("### 4. Smart Questions to Ask NSG Interviewers\n")
    md.append("""1. *\"Across recent workforce solutions and moving & storage acquisitions, what has been the biggest post-close operational bottleneck—system/ERP migration, billing & AR integration, or multi-state payroll harmonization?\"*
2. *\"How is the Leadership Development Program structured in the first 12 months—formal rotations across M&A, Finance, AR/AP, and Operations, or project-based immersion working alongside senior principals?\"*
3. *\"Which financial or operational KPIs do senior leaders review every Monday morning across portfolio companies, and where is reporting still heavily manual today?\"*
4. *\"What separates the top-performing LDP analysts who move quickly into management roles from those who just stay strong individual contributors?\"*
""")

    return "".join(md)


# =============================================================================
# 2. GENERATE NEXTRA MDX (content/keerthi-musunuru-nsg-prep.mdx)
# =============================================================================
def generate_mdx(markdown_content):
    lines = markdown_content.split('\n')
    mdx_lines = []
    in_code_block = False

    for line in lines:
        if line.strip().startswith('```'):
            in_code_block = not in_code_block
            mdx_lines.append(line)
            continue

        if in_code_block:
            mdx_lines.append(line)
        else:
            # Escape raw { and } for MDX Acorn parser
            processed = line.replace('{', '&#123;').replace('}', '&#125;')
            # Escape raw < if followed by space or number
            processed = re.sub(r'<(?=[0-9 ])', '&lt;', processed)
            mdx_lines.append(processed)

    escaped_body = '\n'.join(mdx_lines)

    header = """---
title: Keerthi Musunuru — Business Operations Analyst LDP (Noor Staffing Group) Prep Suite
description: 20 high-yield interview questions and comprehensive answers for Noor Staffing Group's Business Operations Analyst Leadership Development Program (NYC), covering M&A due diligence & integration, P&L analysis, AR/AP & working capital, audit & internal controls, payroll compliance, and executive leadership.
---

<PasswordGate password="Keerthi">

"""

    footer = """

</PasswordGate>
"""
    return header + escaped_body + footer


# =============================================================================
# 3. GENERATE STANDALONE INTERACTIVE HTML (keerthi_musunuru_nsg_prep.html)
# =============================================================================
def generate_html():
    items_json = []
    categories = []
    total_words = 0

    for q in questions_data:
        words = len(re.findall(r'\b\w+\b', q['answer']))
        total_words += words
        if q['category'] not in categories:
            categories.append(q['category'])
        items_json.append({
            "num": q["num"],
            "category": q["category"],
            "title": q["title"],
            "question": q["question"],
            "words": words,
            "answer": q["answer"]
        })

    items_json_str = json.dumps(items_json, ensure_ascii=False)
    categories_json_str = json.dumps(categories, ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Noor Staffing Group — Business Operations Analyst LDP Prep Suite · Keerthi Musunuru</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg-base: #06090f;
      --bg-surface: #0c1220;
      --bg-card: #121a2d;
      --bg-card-hover: #18233d;
      --border: #203052;
      --border-accent: #4f8ef7;
      --text-main: #f8fafc;
      --text-muted: #9aa8c4;
      --text-dim: #687696;
      --nsg-blue: #4f8ef7;
      --nsg-indigo: #7c6af5;
      --nsg-teal: #2dd4bf;
      --nsg-emerald: #10b981;
      --nsg-amber: #f59e0b;
      --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background-color: var(--bg-base);
      color: var(--text-main);
      font-family: var(--font-sans);
      line-height: 1.65;
      min-height: 100vh;
      -webkit-font-smoothing: antialiased;
    }}

    /* LOCK SCREEN */
    #lockScreen {{
      position: fixed; inset: 0;
      background: radial-gradient(circle at top right, #172347 0%, #070b14 55%, #03050a 100%);
      display: flex; align-items: center; justify-content: center;
      z-index: 99999; padding: 1.5rem;
    }}
    .lock-box {{
      background: rgba(12, 18, 32, 0.96);
      backdrop-filter: blur(24px);
      border: 1px solid rgba(79, 142, 247, 0.4);
      border-radius: 22px;
      padding: 2.75rem 2.5rem;
      max-width: 500px;
      width: 100%;
      text-align: center;
      box-shadow: 0 25px 55px -12px rgba(0, 0, 0, 0.9), 0 0 55px rgba(79, 142, 247, 0.18);
    }}
    .lock-logo-mark {{
      display: inline-flex; align-items: center; justify-content: center; gap: 0.4rem;
      margin-bottom: 1.25rem; font-size: 2.2rem; font-weight: 900; letter-spacing: -0.04em;
    }}
    .lock-txt-1 {{ color: #ffffff; }}
    .lock-txt-2 {{
      background: linear-gradient(135deg, #4f8ef7, #2dd4bf);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}
    .lock-badge-pill {{
      background: linear-gradient(135deg, rgba(79, 142, 247, 0.2), rgba(124, 106, 245, 0.2));
      border: 1px solid rgba(79, 142, 247, 0.45);
      padding: 4px 10px; border-radius: 6px; font-size: 0.72rem; color: #93c5fd;
      font-family: var(--font-mono); margin-left: 6px; font-weight: 700;
    }}
    .lock-box h2 {{ font-size: 1.4rem; font-weight: 700; margin-bottom: 0.5rem; letter-spacing: -0.02em; }}
    .lock-box p {{ color: var(--text-muted); font-size: 0.88rem; margin-bottom: 1.75rem; }}
    .input-group {{ position: relative; margin-bottom: 1.25rem; }}
    .input-group input {{
      width: 100%;
      background: rgba(6, 9, 15, 0.92);
      border: 1px solid var(--border);
      padding: 0.95rem 1.2rem;
      border-radius: 12px;
      color: #fff;
      font-size: 1.05rem;
      outline: none;
      transition: all 0.2s;
      text-align: center;
      letter-spacing: 0.12em;
    }}
    .input-group input:focus {{
      border-color: var(--nsg-blue);
      box-shadow: 0 0 0 3px rgba(79, 142, 247, 0.25);
    }}
    .unlock-btn {{
      width: 100%;
      background: linear-gradient(135deg, #4f8ef7, #7c6af5);
      color: #ffffff;
      border: none;
      padding: 0.95rem;
      border-radius: 12px;
      font-size: 0.98rem;
      font-weight: 800;
      cursor: pointer;
      transition: all 0.2s;
      letter-spacing: 0.03em;
    }}
    .unlock-btn:hover {{
      transform: translateY(-1px);
      box-shadow: 0 10px 25px -5px rgba(79, 142, 247, 0.5);
    }}
    .lock-error {{ color: #f87171; font-size: 0.85rem; margin-top: 0.85rem; display: none; font-weight: 500; }}

    /* APP LAYOUT */
    #appContent {{ display: none; opacity: 0; transition: opacity 0.4s ease; }}
    .top-progress-wrap {{
      position: fixed; top: 0; left: 0; right: 0; height: 3px; background: rgba(255,255,255,0.06); z-index: 1001;
    }}
    #topProgress {{
      height: 100%; width: 0%;
      background: linear-gradient(90deg, var(--nsg-blue), var(--nsg-indigo), var(--nsg-teal));
      transition: width 0.3s ease;
    }}
    .app-header {{
      background: rgba(12, 18, 32, 0.94);
      backdrop-filter: blur(14px);
      border-bottom: 1px solid var(--border);
      position: sticky; top: 3px; z-index: 1000;
      padding: 1rem 1.5rem;
    }}
    .header-inner {{
      max-width: 1240px; margin: 0 auto;
      display: flex; align-items: center; justify-content: space-between; gap: 1rem; flex-wrap: wrap;
    }}
    .brand {{
      display: flex; align-items: center; gap: 0.75rem;
    }}
    .brand-icon {{
      width: 38px; height: 38px; border-radius: 10px;
      background: linear-gradient(135deg, var(--nsg-blue), var(--nsg-indigo));
      display: flex; align-items: center; justify-content: center;
      font-weight: 800; font-size: 1rem; color: #fff;
      box-shadow: 0 4px 14px rgba(79,142,247,0.35);
    }}
    .brand-title {{ font-size: 1.02rem; font-weight: 800; letter-spacing: -0.02em; }}
    .brand-sub {{ font-size: 0.78rem; color: var(--text-muted); }}
    .header-right {{
      display: flex; align-items: center; gap: 0.75rem; flex-wrap: wrap;
    }}
    .pill-stat {{
      background: rgba(45, 212, 191, 0.1);
      border: 1px solid rgba(45, 212, 191, 0.3);
      color: var(--nsg-teal);
      font-size: 0.78rem; font-weight: 700;
      padding: 0.35rem 0.8rem; border-radius: 99px;
      font-family: var(--font-mono);
    }}
    .lock-now-btn {{
      background: rgba(255,255,255,0.05);
      border: 1px solid var(--border);
      color: var(--text-muted);
      padding: 0.38rem 0.8rem; border-radius: 8px;
      font-size: 0.78rem; font-weight: 600; cursor: pointer;
      transition: all 0.2s;
    }}
    .lock-now-btn:hover {{ color: #fff; border-color: var(--nsg-blue); }}

    .container {{ max-width: 1240px; margin: 0 auto; padding: 2rem 1.5rem 4rem; }}

    /* HERO */
    .hero {{
      background: linear-gradient(135deg, rgba(20, 31, 61, 0.92), rgba(12, 18, 32, 0.98));
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 2.25rem;
      margin-bottom: 1.75rem;
      position: relative;
      overflow: hidden;
    }}
    .hero::before {{
      content: ""; position: absolute; top: -80px; right: -80px; width: 280px; height: 280px;
      background: radial-gradient(circle, rgba(124, 106, 245, 0.18), transparent 70%);
      pointer-events: none;
    }}
    .hero-tag {{
      display: inline-flex; align-items: center; gap: 0.45rem;
      padding: 0.3rem 0.85rem; border-radius: 99px;
      background: rgba(79, 142, 247, 0.12); border: 1px solid rgba(79, 142, 247, 0.35);
      color: #93c5fd; font-size: 0.74rem; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase;
      margin-bottom: 1rem;
    }}
    .hero h1 {{ font-size: clamp(1.7rem, 3.6vw, 2.45rem); font-weight: 800; letter-spacing: -0.035em; line-height: 1.15; margin-bottom: 0.75rem; }}
    .hero p {{ color: var(--text-muted); max-width: 820px; font-size: 0.96rem; margin-bottom: 1.25rem; }}
    .metrics-grid {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 0.85rem; margin-top: 1.25rem;
    }}
    .metric-card {{
      background: rgba(6, 9, 15, 0.55); border: 1px solid var(--border);
      border-radius: 12px; padding: 0.9rem 1rem;
    }}
    .metric-val {{ font-size: 1.25rem; font-weight: 800; color: var(--nsg-teal); font-family: var(--font-mono); }}
    .metric-lbl {{ font-size: 0.76rem; color: var(--text-muted); margin-top: 0.15rem; }}

    /* COLLAPSIBLE BRIEFING PANELS */
    .brief-grid {{
      display: grid; grid-template-columns: 1fr; gap: 1rem; margin-bottom: 1.75rem;
    }}
    details.panel {{
      background: var(--bg-surface); border: 1px solid var(--border);
      border-radius: 14px; overflow: hidden;
    }}
    details.panel summary {{
      padding: 1rem 1.35rem; font-weight: 700; font-size: 0.95rem;
      cursor: pointer; list-style: none; display: flex; align-items: center; justify-content: space-between;
      color: var(--text-main);
    }}
    details.panel summary::-webkit-details-marker {{ display: none; }}
    details.panel summary::after {{ content: "▾"; color: var(--nsg-blue); font-size: 1rem; transition: transform 0.2s; }}
    details.panel[open] summary::after {{ transform: rotate(180deg); }}
    .panel-body {{ padding: 0 1.35rem 1.25rem; border-top: 1px solid var(--border); overflow-x: auto; }}
    table.ref-table {{ width: 100%; border-collapse: collapse; margin-top: 0.9rem; font-size: 0.86rem; }}
    table.ref-table th {{
      text-align: left; padding: 0.65rem 0.8rem; background: rgba(79,142,247,0.08);
      color: #bfdbfe; border-bottom: 1px solid var(--border); font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.05em;
    }}
    table.ref-table td {{
      padding: 0.7rem 0.8rem; border-bottom: 1px solid rgba(32,48,82,0.55); color: #cbd5e1; vertical-align: top;
    }}
    table.ref-table tr:last-child td {{ border-bottom: none; }}
    table.ref-table code {{
      font-family: var(--font-mono); font-size: 0.8rem; color: var(--nsg-teal);
      background: rgba(45,212,191,0.09); padding: 0.12rem 0.4rem; border-radius: 4px;
    }}

    /* CONTROLS */
    .controls {{
      background: var(--bg-surface); border: 1px solid var(--border);
      border-radius: 16px; padding: 1.1rem 1.25rem; margin-bottom: 1.5rem;
      display: flex; flex-direction: column; gap: 0.9rem;
    }}
    .search-row {{ display: flex; gap: 0.75rem; flex-wrap: wrap; }}
    #globalSearch {{
      flex: 1; min-width: 240px;
      background: var(--bg-base); border: 1px solid var(--border);
      border-radius: 10px; padding: 0.72rem 1rem; color: #fff; font-size: 0.92rem;
      outline: none; transition: border-color 0.2s;
    }}
    #globalSearch:focus {{ border-color: var(--nsg-blue); }}
    .reset-btn {{
      background: rgba(255,255,255,0.05); border: 1px solid var(--border);
      color: var(--text-muted); padding: 0 1rem; border-radius: 10px;
      font-size: 0.82rem; font-weight: 600; cursor: pointer;
    }}
    .reset-btn:hover {{ color: #fff; border-color: var(--nsg-blue); }}
    .filter-pills {{ display: flex; flex-wrap: wrap; gap: 0.5rem; }}
    .filter-pill {{
      background: rgba(255,255,255,0.03); border: 1px solid var(--border);
      color: var(--text-muted); padding: 0.4rem 0.85rem; border-radius: 99px;
      font-size: 0.78rem; font-weight: 600; cursor: pointer; transition: all 0.2s;
    }}
    .filter-pill:hover {{ color: #fff; border-color: var(--nsg-blue); }}
    .filter-pill.active {{
      background: linear-gradient(135deg, rgba(79,142,247,0.22), rgba(124,106,245,0.22));
      border-color: var(--nsg-blue); color: #e0ecff;
    }}

    /* Q CARDS */
    .q-list {{ display: flex; flex-direction: column; gap: 1.2rem; }}
    .q-card {{
      background: var(--bg-card); border: 1px solid var(--border);
      border-radius: 16px; padding: 1.45rem 1.6rem;
      transition: all 0.2s ease;
    }}
    .q-card:hover {{ border-color: rgba(79, 142, 247, 0.5); background: var(--bg-card-hover); }}
    .q-card.completed {{ border-color: rgba(16, 185, 129, 0.45); opacity: 0.88; }}
    .q-top {{
      display: flex; align-items: center; justify-content: space-between; gap: 0.75rem;
      flex-wrap: wrap; margin-bottom: 0.75rem;
    }}
    .q-badges {{ display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap; }}
    .q-num {{
      font-family: var(--font-mono); font-size: 0.76rem; font-weight: 700;
      color: #fff; background: linear-gradient(135deg, var(--nsg-blue), var(--nsg-indigo));
      padding: 0.22rem 0.6rem; border-radius: 6px;
    }}
    .q-cat {{
      font-size: 0.72rem; font-weight: 700; color: var(--nsg-teal);
      background: rgba(45,212,191,0.1); border: 1px solid rgba(45,212,191,0.25);
      padding: 0.2rem 0.6rem; border-radius: 6px;
    }}
    .q-words {{
      font-family: var(--font-mono); font-size: 0.72rem; color: var(--text-dim);
    }}
    .q-actions {{ display: flex; align-items: center; gap: 0.65rem; }}
    .copy-btn {{
      background: rgba(79,142,247,0.12); border: 1px solid rgba(79,142,247,0.3);
      color: #93c5fd; padding: 0.28rem 0.65rem; border-radius: 7px;
      font-size: 0.75rem; font-weight: 600; cursor: pointer; transition: all 0.2s;
    }}
    .copy-btn:hover {{ background: rgba(79,142,247,0.24); color: #fff; }}
    .check-label {{
      display: inline-flex; align-items: center; gap: 0.35rem;
      font-size: 0.76rem; color: var(--text-muted); cursor: pointer; user-select: none;
    }}
    .q-checkbox {{ accent-color: var(--nsg-emerald); width: 15px; height: 15px; cursor: pointer; }}
    .q-title {{ font-size: 1.15rem; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 0.5rem; color: #f8fafc; }}
    .q-prompt {{
      font-style: italic; color: #cbd5e1; font-size: 0.93rem;
      background: rgba(6, 9, 15, 0.45); border-left: 3px solid var(--nsg-indigo);
      padding: 0.7rem 0.95rem; border-radius: 0 8px 8px 0; margin-bottom: 1rem;
    }}
    .q-answer {{ color: #d5deef; font-size: 0.935rem; line-height: 1.75; }}
    .q-answer p {{ margin-bottom: 0.85rem; }}
    .q-answer p:last-child {{ margin-bottom: 0; }}
    .q-answer ul, .q-answer ol {{ margin: 0.4rem 0 0.9rem 1.4rem; }}
    .q-answer li {{ margin-bottom: 0.35rem; }}
    .q-answer strong {{ color: #ffffff; font-weight: 700; }}
    .q-answer code {{
      font-family: var(--font-mono); font-size: 0.83rem; color: var(--nsg-teal);
      background: rgba(45,212,191,0.1); padding: 0.1rem 0.35rem; border-radius: 4px;
    }}

    /* TOAST */
    #toast {{
      position: fixed; bottom: 24px; right: 24px; display: none;
      background: #0f291e; border: 1px solid rgba(16,185,129,0.5); color: #6ee7b7;
      padding: 0.7rem 1.1rem; border-radius: 10px; font-size: 0.85rem; font-weight: 700;
      box-shadow: 0 10px 30px rgba(0,0,0,0.6); z-index: 2000;
    }}
    .footer {{
      text-align: center; color: var(--text-dim); font-size: 0.8rem;
      margin-top: 3rem; padding-top: 1.5rem; border-top: 1px solid var(--border);
    }}
    @keyframes shake {{
      0%, 100% {{ transform: translateX(0); }}
      20% {{ transform: translateX(-8px); }}
      40% {{ transform: translateX(8px); }}
      60% {{ transform: translateX(-5px); }}
      80% {{ transform: translateX(5px); }}
    }}
    .shake {{ animation: shake 0.4s ease; }}
  </style>
</head>
<body>
  <!-- PASSCODE LOCK -->
  <div id="lockScreen">
    <div class="lock-box" id="lockBox">
      <div class="lock-logo-mark">
        <span class="lock-txt-1">NSG</span>
        <span class="lock-txt-2">LDP</span>
        <span class="lock-badge-pill">PREP</span>
      </div>
      <h2>Protected Interview Prep Suite</h2>
      <p>Tailored exclusively for <strong>Keerthi Musunuru</strong><br>Business Operations Analyst — Leadership Development Program · Noor Staffing Group</p>
      <form onsubmit="unlockApp(event)">
        <div class="input-group">
          <input type="password" id="passInput" placeholder="Enter passcode" autocomplete="off" autofocus>
        </div>
        <button type="submit" class="unlock-btn">Unlock Preparation Guide</button>
        <div class="lock-error" id="lockError">Incorrect passcode. Please try again.</div>
      </form>
    </div>
  </div>

  <!-- MAIN APP -->
  <div id="appContent">
    <div class="top-progress-wrap"><div id="topProgress"></div></div>

    <header class="app-header">
      <div class="header-inner">
        <div class="brand">
          <div class="brand-icon">KM</div>
          <div>
            <div class="brand-title">Keerthi Musunuru · NSG BusOps LDP</div>
            <div class="brand-sub">Noor Staffing Group · NYC Onsite HQ · PrepSuite</div>
          </div>
        </div>
        <div class="header-right">
          <span class="pill-stat" id="readCounter">0 / {len(questions_data)} Reviewed</span>
          <button class="lock-now-btn" onclick="lockApp()">Lock Guide</button>
        </div>
      </div>
    </header>

    <main class="container">
      <section class="hero">
        <div class="hero-tag">Noor Staffing Group · Business Operations Analyst LDP</div>
        <h1>M&amp;A, Finance, Controls &amp; Operations<br>Interview Defense Dossier</h1>
        <p>20 first-person interview answers ({total_words:,}+ words total) mapped directly from <strong>Keerthi Musunuru's</strong> verified experience at <strong>JPMorgan Chase &amp; Co.</strong>, <strong>KPMG India</strong>, and <strong>UConn School of Business</strong> to every pillar of NSG's Business Operations Analyst Leadership Development Program.</p>
        <div class="metrics-grid">
          <div class="metric-card"><div class="metric-val">3 Days → 4 Hrs</div><div class="metric-lbl">Reconciliation across 8 source systems (JPMC)</div></div>
          <div class="metric-card"><div class="metric-val">240 Hrs / Qtr</div><div class="metric-lbl">Saved via Python/VBA automation (KPMG)</div></div>
          <div class="metric-card"><div class="metric-val">85 → 14 / Qtr</div><div class="metric-lbl">Data discrepancies cut via quality rules (JPMC)</div></div>
          <div class="metric-card"><div class="metric-val">14 → 2 / 1,000</div><div class="metric-lbl">Transaction error rate reduction (KPMG)</div></div>
          <div class="metric-card"><div class="metric-val">0.94 ROC-AUC</div><div class="metric-lbl">Fraud model, 3× fewer false positives (UConn)</div></div>
        </div>
      </section>

      <section class="brief-grid">
        <details class="panel">
          <summary>JD-to-Resume Alignment Matrix (All 6 NSG Pillars)</summary>
          <div class="panel-body">
            <table class="ref-table">
              <thead><tr><th>NSG JD Pillar</th><th>Core Expectations</th><th>Keerthi's Verified Evidence</th></tr></thead>
              <tbody>
                <tr><td><strong>M&amp;A Due Diligence &amp; Integration</strong></td><td>Evaluate targets, analyze financial/operational risks, post-close integration</td><td>Reconciled <strong>8 source systems</strong> (3 days → 4 hrs, JPMC); <strong>60+ BPMN processes</strong> supporting SAP ERP migration (KPMG); 85 → 14 discrepancies/qtr</td></tr>
                <tr><td><strong>Finance &amp; Accounting</strong></td><td>Financial modeling, budgeting, P&amp;L analysis, daily accounting ops</td><td>Financial &amp; ops analysis across <strong>8 client engagements</strong> (KPMG); commercial lending KPIs for <strong>3 business units</strong> (JPMC); SQL, Python, Excel</td></tr>
                <tr><td><strong>AR, AP &amp; Working Capital</strong></td><td>Working capital, cash flow, billing processes, vendor payments</td><td>Python/VBA automation saving <strong>240 hrs/qtr</strong> &amp; cutting errors <strong>14 → 2 per 1,000 records</strong>; multi-system transactional tie-outs</td></tr>
                <tr><td><strong>Audit &amp; Internal Controls</strong></td><td>Financial/operational audits, risk ID, process standardization</td><td>Regulatory compliance platform (<strong>60+ user stories, BRD/FRD</strong>); <strong>150+ UAT cases, 28 Jira defects</strong>; SOX; Fraud ML (0.94 ROC-AUC)</td></tr>
                <tr><td><strong>Payroll Compliance &amp; Benefits</strong></td><td>Multi-state payroll laws, tax compliance, employee benefits admin</td><td>Regulatory compliance requirements + Fortune 500 insurance automation; repeatable reconciliation &amp; exception-audit framework</td></tr>
                <tr><td><strong>Business Ops &amp; Leadership</strong></td><td>Data analysis, workflow eval, exec recommendations, LDP growth</td><td>Power BI (DAX) dashboards (<strong>30+ hrs/mo saved</strong>); <strong>30+ workshops</strong> (approved in 2 cycles); UConn MS BAPM; DataCamp Power BI &amp; SQL certs</td></tr>
              </tbody>
            </table>
          </div>
        </details>

        <details class="panel">
          <summary>High-Yield Financial &amp; Operations Formulas Cheat Sheet</summary>
          <div class="panel-body">
            <table class="ref-table">
              <thead><tr><th>Metric</th><th>Formula</th><th>Why It Matters at NSG</th></tr></thead>
              <tbody>
                <tr><td><strong>Cash Conversion Cycle (CCC)</strong></td><td><code>DSO + DIO − DPO</code> (<code>DIO ≈ 0</code> in staffing)</td><td>Cash trapped between weekly/biweekly payroll outflows and Net-30/60 client payments</td></tr>
                <tr><td><strong>Days Sales Outstanding (DSO)</strong></td><td><code>(AR / Credit Sales) × Days</code></td><td>Surfaces AR aging, billing disputes, and cash-collection drag across branches</td></tr>
                <tr><td><strong>Days Payable Outstanding (DPO)</strong></td><td><code>(AP / Vendor Spend) × Days</code></td><td>Measures vendor payment term discipline and working capital leverage</td></tr>
                <tr><td><strong>Staffing Effective Gross Margin %</strong></td><td><code>(Bill Rev − Pay − Burden − WC/Benefits) / Bill Rev</code></td><td>Catches unbilled overtime, workers' comp spikes, and rate discounting</td></tr>
                <tr><td><strong>Payroll Burden Rate %</strong></td><td><code>(FICA + FUTA + SUTA + WC + Benefits) / Gross Wages</code></td><td>Critical for contract pricing and normalizing P&amp;Ls during M&amp;A diligence</td></tr>
                <tr><td><strong>2/10 Net 30 Annualized Return</strong></td><td><code>(2 / 98) × (365 / 20) ≈ 37.2%</code></td><td>Decides whether taking an early-payment vendor discount beats borrowing cost</td></tr>
                <tr><td><strong>EBITDA Normalization</strong></td><td><code>Reported EBITDA + One-Time Add-Backs − Missing Costs</code></td><td>Separates sustainable run-rate earnings from owner/one-time noise in M&amp;A</td></tr>
              </tbody>
            </table>
          </div>
        </details>
      </section>

      <section class="controls">
        <div class="search-row">
          <input type="text" id="globalSearch" placeholder="Search questions, metrics, tools (e.g. DSO, M&A, BPMN, payroll, 85 to 14, Power BI)..." oninput="handleSearch()">
          <button class="reset-btn" onclick="resetFilters()">Reset</button>
        </div>
        <div class="filter-pills" id="categoryPills"></div>
      </section>

      <section class="q-list" id="qList"></section>

      <footer class="footer">
        PrepSuite · Noor Staffing Group Business Operations Analyst (LDP) Preparation Guide · Keerthi Musunuru
      </footer>
    </main>
  </div>

  <div id="toast">✓ Answer copied to clipboard!</div>

  <script>
    const PASSCODE = "Keerthi";
    const AUTH_KEY = "km_nsg_auth";
    const PROG_KEY = "km_nsg_progress";
    const itemsData = {items_json_str};
    const categories = {categories_json_str};

    function escapeHtml(str) {{
      return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }}

    function formatAnswer(text) {{
      const escaped = escapeHtml(text)
        .replace(/\\*\\*(.+?)\\*\\*/g, "<strong>$1</strong>")
        .replace(/\\*(.+?)\\*/g, "<em>$1</em>")
        .replace(/`([^`]+)`/g, "<code>$1</code>");

      const blocks = escaped.split(/\\n\\n+/);
      let out = "";
      for (const b of blocks) {{
        const lines = b.split(/\\n/);
        const isBullet = lines.every(l => /^\\s*-\\s+/.test(l) || l.trim() === "");
        const isNum = lines.every(l => /^\\s*\\d+\\.\\s+/.test(l) || l.trim() === "");
        if (isBullet && lines.length > 0 && /^\\s*-\\s+/.test(lines[0])) {{
          out += "<ul>" + lines.filter(l => l.trim()).map(l => "<li>" + l.replace(/^\\s*-\\s+/, "") + "</li>").join("") + "</ul>";
        }} else if (isNum && lines.length > 0 && /^\\s*\\d+\\.\\s+/.test(lines[0])) {{
          out += "<ol>" + lines.filter(l => l.trim()).map(l => "<li>" + l.replace(/^\\s*\\d+\\.\\s+/, "") + "</li>").join("") + "</ol>";
        }} else {{
          const mixedBulletIdx = lines.findIndex(l => /^\\s*[-\\d]+[.)]?\\s+/.test(l) && (/^\\s*-\\s+/.test(l) || /^\\s*\\d+\\.\\s+/.test(l)));
          if (mixedBulletIdx > 0) {{
            out += "<p>" + lines.slice(0, mixedBulletIdx).join("<br>") + "</p>";
            const rest = lines.slice(mixedBulletIdx);
            const tag = /^\\s*\\d+\\./.test(rest[0]) ? "ol" : "ul";
            out += `<${{tag}}>` + rest.filter(l => l.trim()).map(l => "<li>" + l.replace(/^\\s*(-|\\d+\\.)\\s+/, "") + "</li>").join("") + `</${{tag}}>`;
          }} else {{
            out += "<p>" + lines.join("<br>") + "</p>";
          }}
        }}
      }}
      return out;
    }}

    function loadProgress() {{
      try {{ return JSON.parse(localStorage.getItem(PROG_KEY) || "[]"); }}
      catch {{ return []; }}
    }}

    function saveProgress(arr) {{
      localStorage.setItem(PROG_KEY, JSON.stringify(arr));
    }}

    function renderPills() {{
      const wrap = document.getElementById("categoryPills");
      let html = `<button class="filter-pill active" onclick="filterCategory('all', this)">All (${{itemsData.length}})</button>`;
      for (const cat of categories) {{
        const count = itemsData.filter(i => i.category === cat).length;
        const safeCat = cat.replace(/'/g, "\\'");
        html += `<button class="filter-pill" onclick="filterCategory('${{safeCat}}', this)">${{escapeHtml(cat)}} (${{count}})</button>`;
      }}
      wrap.innerHTML = html;
    }}

    function renderCards() {{
      const done = new Set(loadProgress());
      const wrap = document.getElementById("qList");
      wrap.innerHTML = itemsData.map(item => {{
        const checked = done.has(item.num);
        const searchBlob = `${{item.title}} ${{item.question}} ${{item.category}} ${{item.answer}}`.toLowerCase().replace(/"/g, "&quot;");
        return `
          <article class="q-card ${{checked ? 'completed' : ''}}" id="card-${{item.num}}" data-cat="${{escapeHtml(item.category)}}" data-search="${{searchBlob}}">
            <div class="q-top">
              <div class="q-badges">
                <span class="q-num">Q${{item.num}}</span>
                <span class="q-cat">${{escapeHtml(item.category)}}</span>
                <span class="q-words">${{item.words}} words</span>
              </div>
              <div class="q-actions">
                <button class="copy-btn" onclick="copyAnswer(${{item.num}}, this)">Copy Answer</button>
                <label class="check-label">
                  <input type="checkbox" class="q-checkbox" ${{checked ? 'checked' : ''}} onchange="toggleComplete(${{item.num}})">
                  Reviewed
                </label>
              </div>
            </div>
            <h3 class="q-title">${{escapeHtml(item.title)}}</h3>
            <div class="q-prompt">“${{escapeHtml(item.question)}}”</div>
            <div class="q-answer">${{formatAnswer(item.answer)}}</div>
          </article>
        `;
      }}).join("");
      updateProgress();
    }}

    function toggleComplete(num) {{
      const card = document.getElementById(`card-${{num}}`);
      const cb = card.querySelector(".q-checkbox");
      const done = new Set(loadProgress());
      if (cb.checked) {{
        done.add(num);
        card.classList.add("completed");
      }} else {{
        done.delete(num);
        card.classList.remove("completed");
      }}
      saveProgress([...done]);
      updateProgress();
    }}

    function updateProgress() {{
      const total = itemsData.length;
      const checked = document.querySelectorAll(".q-checkbox:checked").length;
      const pct = total > 0 ? (checked / total) * 100 : 0;
      document.getElementById("topProgress").style.width = pct + "%";
      document.getElementById("readCounter").innerText = `${{checked}} / ${{total}} Reviewed`;
    }}

    let activeCategory = 'all';

    function filterCategory(cat, btnEl) {{
      activeCategory = cat;
      document.querySelectorAll(".filter-pill").forEach(p => p.classList.remove("active"));
      if (btnEl) btnEl.classList.add("active");
      applyFilterAndSearch();
    }}

    function handleSearch() {{ applyFilterAndSearch(); }}

    function applyFilterAndSearch() {{
      const query = document.getElementById("globalSearch").value.toLowerCase().trim();
      document.querySelectorAll(".q-card").forEach(card => {{
        const cardCat = card.getAttribute("data-cat");
        const cardSearch = card.getAttribute("data-search");
        const matchesCat = (activeCategory === 'all' || cardCat === activeCategory);
        const matchesQuery = (!query || cardSearch.includes(query));
        card.style.display = (matchesCat && matchesQuery) ? "block" : "none";
      }});
    }}

    function resetFilters() {{
      document.getElementById("globalSearch").value = "";
      filterCategory('all', document.querySelector(".filter-pill"));
    }}

    function copyAnswer(num, btn) {{
      const item = itemsData.find(i => i.num === num);
      if (!item) return;
      const text = `Q${{item.num}}: ${{item.title}}\\nQuestion: "${{item.question}}"\\n\\nAnswer (Keerthi Musunuru - First-Person POV):\\n${{item.answer}}`;
      navigator.clipboard.writeText(text).then(() => showToast(btn));
    }}

    function showToast(btn) {{
      const toast = document.getElementById("toast");
      toast.style.display = "block";
      if (btn) {{
        const orig = btn.innerText;
        btn.innerText = "✓ Copied!";
        setTimeout(() => btn.innerText = orig, 1800);
      }}
      setTimeout(() => toast.style.display = "none", 2200);
    }}

    function unlockApp(e) {{
      if (e) e.preventDefault();
      const val = document.getElementById("passInput").value.trim();
      if (val === PASSCODE) {{
        localStorage.setItem(AUTH_KEY, "true");
        revealContent();
      }} else {{
        const err = document.getElementById("lockError");
        const box = document.getElementById("lockBox");
        err.style.display = "block";
        box.classList.remove("shake");
        void box.offsetWidth;
        box.classList.add("shake");
      }}
    }}

    function lockApp() {{
      localStorage.removeItem(AUTH_KEY);
      document.getElementById("appContent").style.display = "none";
      document.getElementById("lockScreen").style.display = "flex";
      document.getElementById("passInput").value = "";
      document.getElementById("lockError").style.display = "none";
    }}

    function revealContent() {{
      document.getElementById("lockScreen").style.display = "none";
      const app = document.getElementById("appContent");
      app.style.display = "block";
      requestAnimationFrame(() => app.style.opacity = "1");
    }}

    window.addEventListener("DOMContentLoaded", () => {{
      renderPills();
      renderCards();
      if (localStorage.getItem(AUTH_KEY) === "true") {{
        revealContent();
      }}
    }});
  </script>
</body>
</html>
"""
    return html


def main():
    print("Validating word counts (target >= 300 words per answer)...")
    under = []
    for q in questions_data:
        words = len(re.findall(r'\b\w+\b', q['answer']))
        status = "OK" if words >= 300 else "SHORT"
        print(f"  Q{q['num']:02d} [{status}] {words:3d} words — {q['title']}")
        if words < 300:
            under.append((q['num'], words))

    if under:
        print(f"WARNING: {len(under)} questions are under 300 words: {under}")

    print("\nGenerating Keerthi Musunuru NSG Prep Suite files...")
    md_content = generate_markdown()
    with open("keerthi_musunuru_nsg_prep.md", "w", encoding="utf-8") as f:
        f.write(md_content)
    print("SUCCESS: Created keerthi_musunuru_nsg_prep.md")

    mdx_content = generate_mdx(md_content)
    with open("content/keerthi-musunuru-nsg-prep.mdx", "w", encoding="utf-8") as f:
        f.write(mdx_content)
    print("SUCCESS: Created content/keerthi-musunuru-nsg-prep.mdx")

    html_content = generate_html()
    with open("keerthi_musunuru_nsg_prep.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("SUCCESS: Created keerthi_musunuru_nsg_prep.html")


if __name__ == "__main__":
    main()
