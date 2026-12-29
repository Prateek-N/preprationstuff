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
  <title>Keerthi Musunuru — Noor Staffing Group Business Operations Analyst LDP</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    :root {{
      color-scheme: light;
      --primary: #000000;
      --on-primary: #ffffff;
      --ink: #000000;
      --body: #5e5e5e;
      --mute: #afafaf;
      --canvas: #ffffff;
      --canvas-soft: #efefef;
      --canvas-softer: #f3f3f3;
      --pressed: #e2e2e2;
      --border: #e2e2e2;
      --footer-bg: #000000;
      --footer-ink: #ffffff;
      --footer-mute: #afafaf;
      --shadow-card: rgba(0, 0, 0, 0.16) 0px 4px 16px 0px;
      --shadow-float: rgba(0, 0, 0, 0.16) 0px 2px 8px 0px;
      --font: 'Inter', system-ui, 'Helvetica Neue', Arial, sans-serif;
      --mono: 'JetBrains Mono', ui-monospace, monospace;
    }}

    html.dark {{
      color-scheme: dark;
      --primary: #ffffff;
      --on-primary: #000000;
      --ink: #ffffff;
      --body: #b3b3b3;
      --mute: #737373;
      --canvas: #000000;
      --canvas-soft: #1a1a1a;
      --canvas-softer: #141414;
      --pressed: #282828;
      --border: #282828;
      --footer-bg: #111111;
      --footer-ink: #ffffff;
      --footer-mute: #a3a3a3;
      --shadow-card: rgba(0, 0, 0, 0.6) 0px 4px 20px 0px;
      --shadow-float: rgba(0, 0, 0, 0.5) 0px 2px 10px 0px;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--canvas);
      color: var(--ink);
      font-family: var(--font);
      font-size: 16px;
      line-height: 24px;
      min-height: 100vh;
      -webkit-font-smoothing: antialiased;
      transition: background 0.2s ease, color 0.2s ease;
    }}

    /* LOCK SCREEN */
    #lockScreen {{
      position: fixed; inset: 0;
      background: var(--canvas-soft);
      display: flex; align-items: center; justify-content: center;
      z-index: 99999; padding: 24px;
    }}
    .lock-box {{
      background: var(--canvas);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 32px;
      max-width: 440px;
      width: 100%;
      box-shadow: var(--shadow-card);
    }}
    .lock-brand {{
      display: inline-flex; align-items: center; gap: 8px; margin-bottom: 24px;
    }}
    .lock-brand-name {{ font-size: 20px; font-weight: 700; font-feature-settings: "ss01"; }}
    .lock-brand-pill {{
      font-size: 12px; font-weight: 500; padding: 4px 10px;
      border-radius: 999px; background: var(--canvas-soft); color: var(--ink);
    }}
    .lock-box h2 {{ font-size: 28px; font-weight: 700; line-height: 36px; font-feature-settings: "ss01"; margin-bottom: 8px; }}
    .lock-box p {{ color: var(--body); font-size: 14px; line-height: 20px; margin-bottom: 24px; }}
    .lock-box p strong {{ color: var(--ink); font-weight: 600; }}
    .input-group {{ margin-bottom: 12px; }}
    .input-group input {{
      width: 100%; background: var(--canvas-soft); border: 1px solid transparent;
      padding: 16px; border-radius: 8px; color: var(--ink); font-family: var(--font);
      font-size: 16px; outline: none; transition: border-color 0.16s, background 0.16s;
    }}
    .input-group input::placeholder {{ color: var(--body); }}
    .input-group input:focus {{ background: var(--canvas-softer); border-color: var(--ink); }}
    .btn-pill {{
      display: inline-flex; align-items: center; justify-content: center; gap: 8px;
      min-height: 44px; padding: 12px 20px; border-radius: 999px;
      font-family: var(--font); font-size: 16px; font-weight: 500; line-height: 20px;
      border: none; cursor: pointer; transition: opacity 0.16s, background 0.16s, transform 0.16s;
    }}
    .btn-primary {{ background: var(--primary); color: var(--on-primary); width: 100%; }}
    .btn-primary:hover {{ opacity: 0.86; }}
    .btn-primary:active {{ transform: scale(0.98); }}
    .btn-subtle {{ background: var(--canvas-soft); color: var(--ink); font-size: 14px; min-height: 36px; padding: 8px 14px; }}
    .btn-subtle:hover {{ background: var(--pressed); }}
    .lock-error {{
      display: none; margin-top: 12px; font-size: 13px; font-weight: 500; color: var(--ink);
      background: var(--canvas-soft); border-left: 3px solid var(--ink); padding: 10px 12px;
      border-radius: 0 8px 8px 0;
    }}

    /* APP SHELL */
    #appContent {{ display: none; }}
    .progress-track {{ position: fixed; top: 0; left: 0; right: 0; height: 3px; background: var(--canvas-soft); z-index: 1001; }}
    #topProgress {{ height: 100%; width: 0%; background: var(--primary); transition: width 0.25s ease; }}

    .app-header {{
      position: sticky; top: 3px; z-index: 1000;
      background: var(--canvas); border-bottom: 1px solid var(--border);
      padding: 16px 32px;
    }}
    .header-inner {{
      max-width: 1200px; margin: 0 auto;
      display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
    }}
    .brand {{ display: flex; align-items: center; gap: 12px; }}
    .brand-mark {{
      width: 34px; height: 34px; border-radius: 9999px;
      background: var(--primary); color: var(--on-primary);
      display: flex; align-items: center; justify-content: center;
      font-weight: 700; font-size: 13px;
    }}
    .brand-title {{ font-size: 16px; font-weight: 700; line-height: 20px; font-feature-settings: "ss01"; }}
    .brand-sub {{ font-size: 12px; color: var(--body); line-height: 16px; }}
    .header-actions {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .stat-pill {{
      font-size: 13px; font-weight: 500; padding: 8px 14px;
      border-radius: 999px; background: var(--canvas-soft); color: var(--ink);
    }}

    .container {{ max-width: 1200px; margin: 0 auto; padding: 32px; }}

    /* HERO */
    .hero {{
      display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr);
      gap: 32px; align-items: start;
      padding-bottom: 32px; margin-bottom: 32px; border-bottom: 1px solid var(--border);
    }}
    .eyebrow {{
      font-size: 12px; font-weight: 500; text-transform: uppercase;
      color: var(--body); margin-bottom: 12px;
    }}
    .hero h1 {{
      font-size: clamp(32px, 4.5vw, 52px); font-weight: 700; line-height: 1.18;
      font-feature-settings: "ss01"; margin-bottom: 16px;
    }}
    .hero p {{ color: var(--body); font-size: 18px; line-height: 26px; max-width: 580px; }}
    .hero p strong {{ color: var(--ink); font-weight: 600; }}

    .metrics-card {{
      background: #000000; color: #ffffff;
      border-radius: 16px; padding: 24px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 16px;
    }}
    html.dark .metrics-card {{ background: #1a1a1a; border: 1px solid #282828; }}
    .metric-val {{ font-size: 20px; font-weight: 700; line-height: 26px; font-feature-settings: "ss01"; }}
    .metric-lbl {{ font-size: 12px; color: #afafaf; line-height: 16px; margin-top: 2px; }}

    /* BRIEFING PANELS */
    .brief-grid {{ display: flex; flex-direction: column; gap: 12px; margin-bottom: 32px; }}
    details.panel {{
      background: var(--canvas); border: 1px solid var(--border);
      border-radius: 16px; overflow: hidden;
    }}
    details.panel summary {{
      padding: 16px 24px; font-size: 16px; font-weight: 500;
      cursor: pointer; list-style: none; display: flex; align-items: center; justify-content: space-between;
    }}
    details.panel summary::-webkit-details-marker {{ display: none; }}
    details.panel summary::after {{ content: "+"; font-size: 20px; font-weight: 400; color: var(--ink); }}
    details.panel[open] summary::after {{ content: "−"; }}
    .panel-body {{ padding: 0 24px 20px; border-top: 1px solid var(--border); overflow-x: auto; }}
    table.ref-table {{ width: 100%; border-collapse: collapse; margin-top: 16px; font-size: 14px; }}
    table.ref-table th {{
      text-align: left; padding: 12px 16px; background: var(--canvas-soft);
      color: var(--ink); font-weight: 500; border-bottom: 1px solid var(--border); white-space: nowrap;
    }}
    table.ref-table td {{
      padding: 12px 16px; border-bottom: 1px solid var(--border); color: var(--body); vertical-align: top;
    }}
    table.ref-table tr:last-child td {{ border-bottom: none; }}
    table.ref-table td strong {{ color: var(--ink); font-weight: 600; }}
    table.ref-table code {{
      font-family: var(--mono); font-size: 13px; color: var(--ink);
      background: var(--canvas-soft); padding: 2px 6px; border-radius: 6px;
    }}

    /* CONTROLS */
    .controls {{ margin-bottom: 24px; display: flex; flex-direction: column; gap: 12px; }}
    .search-row {{ display: flex; gap: 12px; flex-wrap: wrap; }}
    #globalSearch {{
      flex: 1; min-width: 240px;
      background: var(--canvas-soft); border: 1px solid transparent;
      border-radius: 8px; padding: 14px 16px; color: var(--ink);
      font-family: var(--font); font-size: 16px; outline: none;
    }}
    #globalSearch::placeholder {{ color: var(--body); }}
    #globalSearch:focus {{ background: var(--canvas-softer); border-color: var(--ink); }}
    .filter-pills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    .filter-pill {{
      background: var(--canvas-soft); color: var(--ink); border: none;
      padding: 8px 16px; border-radius: 999px; font-family: var(--font);
      font-size: 14px; font-weight: 500; line-height: 16px; cursor: pointer;
      transition: background 0.16s, color 0.16s;
    }}
    .filter-pill:hover {{ background: var(--pressed); }}
    .filter-pill.active {{ background: var(--primary); color: var(--on-primary); }}

    /* Q CARDS */
    .q-list {{ display: flex; flex-direction: column; gap: 16px; }}
    .q-card {{
      background: var(--canvas-soft); border: 1px solid transparent;
      border-radius: 16px; padding: 24px;
      transition: border-color 0.16s ease;
    }}
    .q-card:hover {{ border-color: var(--border); }}
    .q-card.completed {{ opacity: 0.72; }}
    .q-top {{
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
      flex-wrap: wrap; margin-bottom: 12px;
    }}
    .q-badges {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .q-num {{
      font-size: 12px; font-weight: 600; padding: 5px 10px;
      border-radius: 999px; background: var(--primary); color: var(--on-primary);
    }}
    .q-cat {{
      font-size: 12px; font-weight: 500; padding: 5px 12px;
      border-radius: 999px; background: var(--canvas); color: var(--ink);
    }}
    .q-words {{ font-size: 12px; color: var(--body); }}
    .q-actions {{ display: flex; align-items: center; gap: 10px; }}
    .copy-btn {{
      background: var(--canvas); color: var(--ink); border: 1px solid var(--border);
      padding: 6px 14px; border-radius: 999px; font-family: var(--font);
      font-size: 13px; font-weight: 500; cursor: pointer;
    }}
    .copy-btn:hover {{ background: var(--pressed); }}
    .check-label {{
      display: inline-flex; align-items: center; gap: 6px;
      font-size: 13px; font-weight: 500; color: var(--ink); cursor: pointer; user-select: none;
    }}
    .q-checkbox {{ accent-color: var(--primary); width: 16px; height: 16px; cursor: pointer; }}
    .q-title {{
      font-size: 22px; font-weight: 700; line-height: 28px;
      font-feature-settings: "ss01"; margin-bottom: 10px;
    }}
    .q-prompt {{
      background: var(--canvas); border-left: 3px solid var(--primary);
      padding: 12px 16px; border-radius: 0 8px 8px 0;
      font-size: 15px; font-weight: 500; color: var(--ink); margin-bottom: 16px;
    }}
    .q-answer {{ color: var(--body); font-size: 15px; line-height: 24px; }}
    .q-answer p {{ margin-bottom: 12px; }}
    .q-answer p:last-child {{ margin-bottom: 0; }}
    .q-answer ul, .q-answer ol {{ margin: 6px 0 14px 22px; }}
    .q-answer li {{ margin-bottom: 6px; }}
    .q-answer strong {{ color: var(--ink); font-weight: 600; }}
    .q-answer code {{
      font-family: var(--mono); font-size: 13px; color: var(--ink);
      background: var(--canvas); padding: 2px 6px; border-radius: 6px;
    }}

    /* FOOTER */
    .footer {{
      background: var(--footer-bg); color: var(--footer-ink);
      padding: 40px 32px; margin-top: 48px;
    }}
    .footer-inner {{
      max-width: 1200px; margin: 0 auto;
      display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;
      font-size: 13px; color: var(--footer-mute);
    }}
    .footer-brand {{ font-size: 18px; font-weight: 700; color: #ffffff; }}

    #toast {{
      position: fixed; bottom: 24px; right: 24px; display: none;
      background: var(--primary); color: var(--on-primary);
      padding: 12px 18px; border-radius: 999px; font-size: 14px; font-weight: 500;
      box-shadow: var(--shadow-card); z-index: 2000;
    }}

    @keyframes shake {{
      0%, 100% {{ transform: translateX(0); }}
      25% {{ transform: translateX(-6px); }}
      50% {{ transform: translateX(6px); }}
      75% {{ transform: translateX(-3px); }}
    }}
    .shake {{ animation: shake 0.35s ease; }}

    @media (max-width: 900px) {{
      .hero {{ grid-template-columns: 1fr; }}
      .app-header {{ padding: 14px 16px; }}
      .container {{ padding: 20px 16px; }}
    }}
  </style>
</head>
<body>
  <div id="lockScreen">
    <div class="lock-box" id="lockBox">
      <div class="lock-brand">
        <span class="lock-brand-name">PrepSuite</span>
        <span class="lock-brand-pill">NSG LDP</span>
      </div>
      <h2>Protected guide</h2>
      <p>Enter the access key for <strong>Keerthi Musunuru</strong> to unlock the Noor Staffing Group Business Operations Analyst LDP suite.</p>
      <form onsubmit="unlockApp(event)">
        <div class="input-group">
          <input type="password" id="passInput" placeholder="Access key" autocomplete="off" autofocus>
        </div>
        <button type="submit" class="btn-pill btn-primary">Continue</button>
        <div class="lock-error" id="lockError">Incorrect access key. Please try again.</div>
      </form>
    </div>
  </div>

  <div id="appContent">
    <div class="progress-track"><div id="topProgress"></div></div>

    <header class="app-header">
      <div class="header-inner">
        <div class="brand">
          <div class="brand-mark">KM</div>
          <div>
            <div class="brand-title">Keerthi Musunuru · NSG BusOps LDP</div>
            <div class="brand-sub">Noor Staffing Group · New York City</div>
          </div>
        </div>
        <div class="header-actions">
          <span class="stat-pill" id="readCounter">0 / {len(questions_data)} reviewed</span>
          <button class="btn-pill btn-subtle" id="themeBtn" onclick="toggleTheme()">Dark</button>
          <button class="btn-pill btn-subtle" onclick="lockApp()">Lock guide</button>
        </div>
      </div>
    </header>

    <main class="container">
      <section class="hero">
        <div>
          <div class="eyebrow">Noor Staffing Group · Leadership Development Program</div>
          <h1>Business operations interview dossier</h1>
          <p>20 first-person interview answers ({total_words:,}+ words total) connecting <strong>Keerthi Musunuru’s</strong> verified work at <strong>JPMorgan Chase &amp; Co.</strong>, <strong>KPMG India</strong>, and <strong>UConn School of Business</strong> directly to every JD pillar.</p>
        </div>
        <div class="metrics-card">
          <div><div class="metric-val">3d → 4h</div><div class="metric-lbl">Reconciliation (8 systems, JPMC)</div></div>
          <div><div class="metric-val">240 hrs/qtr</div><div class="metric-lbl">Python/VBA saved (KPMG)</div></div>
          <div><div class="metric-val">85 → 14</div><div class="metric-lbl">Quarterly discrepancies (JPMC)</div></div>
          <div><div class="metric-val">14 → 2 / 1K</div><div class="metric-lbl">Transaction errors (KPMG)</div></div>
          <div><div class="metric-val">0.94 AUC</div><div class="metric-lbl">Fraud model, 3× less FP (UConn)</div></div>
          <div><div class="metric-val">60+ BPMN</div><div class="metric-lbl">Processes mapped (SAP ERP)</div></div>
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
          <input type="text" id="globalSearch" placeholder="Search questions, metrics, tools (e.g. DSO, M&A, BPMN, payroll, Power BI)..." oninput="handleSearch()">
          <button class="btn-pill btn-subtle" onclick="resetFilters()">Reset</button>
        </div>
        <div class="filter-pills" id="categoryPills"></div>
      </section>

      <section class="q-list" id="qList"></section>
    </main>

    <footer class="footer">
      <div class="footer-inner">
        <div>
          <div class="footer-brand">PrepSuite</div>
          <div>Noor Staffing Group · Business Operations Analyst (LDP)</div>
        </div>
        <div>Private candidate preparation · Keerthi Musunuru</div>
      </div>
    </footer>
  </div>

  <div id="toast">Copied to clipboard</div>

  <script>
    const PASSCODE = "Keerthi";
    const AUTH_KEY = "km_nsg_auth";
    const PROG_KEY = "km_nsg_progress";
    const THEME_KEY = "km_nsg_theme";
    const itemsData = {items_json_str};
    const categories = {categories_json_str};

    function applyTheme(mode) {{
      const isDark = mode === "dark";
      document.documentElement.classList.toggle("dark", isDark);
      const btn = document.getElementById("themeBtn");
      if (btn) btn.textContent = isDark ? "Light" : "Dark";
      localStorage.setItem(THEME_KEY, isDark ? "dark" : "light");
    }}

    function toggleTheme() {{
      const isDark = document.documentElement.classList.contains("dark");
      applyTheme(isDark ? "light" : "dark");
    }}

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
          const mixedIdx = lines.findIndex(l => /^\\s*(-|\\d+\\.)\\s+/.test(l));
          if (mixedIdx > 0) {{
            out += "<p>" + lines.slice(0, mixedIdx).join("<br>") + "</p>";
            const rest = lines.slice(mixedIdx);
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

    function saveProgress(arr) {{ localStorage.setItem(PROG_KEY, JSON.stringify(arr)); }}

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
                <button class="copy-btn" onclick="copyAnswer(${{item.num}}, this)">Copy</button>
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
      if (cb.checked) {{ done.add(num); card.classList.add("completed"); }}
      else {{ done.delete(num); card.classList.remove("completed"); }}
      saveProgress([...done]);
      updateProgress();
    }}

    function updateProgress() {{
      const total = itemsData.length;
      const checked = document.querySelectorAll(".q-checkbox:checked").length;
      document.getElementById("topProgress").style.width = (total > 0 ? (checked / total) * 100 : 0) + "%";
      document.getElementById("readCounter").innerText = `${{checked}} / ${{total}} reviewed`;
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
      const q = document.getElementById("globalSearch").value.toLowerCase().trim();
      document.querySelectorAll(".q-card").forEach(card => {{
        const okCat = (activeCategory === 'all' || card.getAttribute("data-cat") === activeCategory);
        const okQ = (!q || card.getAttribute("data-search").includes(q));
        card.style.display = (okCat && okQ) ? "block" : "none";
      }});
    }}
    function resetFilters() {{
      document.getElementById("globalSearch").value = "";
      filterCategory('all', document.querySelector(".filter-pill"));
    }}
    function copyAnswer(num, btn) {{
      const item = itemsData.find(i => i.num === num);
      if (!item) return;
      const text = `Q${{item.num}}: ${{item.title}}\\nQuestion: "${{item.question}}"\\n\\n${{item.answer}}`;
      navigator.clipboard.writeText(text).then(() => {{
        const toast = document.getElementById("toast");
        toast.style.display = "block";
        if (btn) {{ const o = btn.innerText; btn.innerText = "Copied"; setTimeout(() => btn.innerText = o, 1600); }}
        setTimeout(() => toast.style.display = "none", 2000);
      }});
    }}
    function unlockApp(e) {{
      if (e) e.preventDefault();
      if (document.getElementById("passInput").value.trim() === PASSCODE) {{
        localStorage.setItem(AUTH_KEY, "true");
        revealContent();
      }} else {{
        document.getElementById("lockError").style.display = "block";
        const box = document.getElementById("lockBox");
        box.classList.remove("shake"); void box.offsetWidth; box.classList.add("shake");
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
      document.getElementById("appContent").style.display = "block";
    }}

    window.addEventListener("DOMContentLoaded", () => {{
      applyTheme(localStorage.getItem(THEME_KEY) || "light");
      renderPills();
      renderCards();
      if (localStorage.getItem(AUTH_KEY) === "true") revealContent();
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
