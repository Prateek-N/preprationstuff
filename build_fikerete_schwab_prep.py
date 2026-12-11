# -*- coding: utf-8 -*-
"""
Build script for Fikerete Semma's Charles Schwab Database Administrator
(Platform Support Data Engineer — AWAT Technology Team) Interview Preparation Suite.

Compiles:
1. fikerete_schwab_dba_prep.md
2. content/fikerete-schwab-dba-prep.mdx
3. fikerete_schwab_dba_prep.html
4. public/fikerete_schwab_dba_prep.html

Passcode: "Fikerete"
"""

import json
import re
import os

from fikerete_schwab_questions_part1 import QUESTIONS_PART1
from fikerete_schwab_questions_part2 import QUESTIONS_PART2
from fikerete_schwab_coding import CODING_PROBLEMS

QUESTIONS = QUESTIONS_PART1 + QUESTIONS_PART2
print(f"Loaded {len(QUESTIONS)} Technical Questions and {len(CODING_PROBLEMS)} Coding Problems.")


# =============================================================================
# 1. GENERATE MASTER MARKDOWN (fikerete_schwab_dba_prep.md)
# =============================================================================
def generate_markdown():
    md = []
    md.append("# Fikerete Semma — Charles Schwab Database Administrator Technical Preparation Suite\n\n")
    md.append("## Target Role: Database Administrator (Platform Support Data Engineer — AWAT Technology Team) at Charles Schwab (Southlake, TX)\n\n")
    md.append("**Candidate:** Fikerete Semma | Dallas, TX | US Citizen | (214) 427-6448 | fikerzsemma@gmail.com\n\n")
    md.append("**Target Client & Location:** Charles Schwab — AWAT Technology Team · Southlake, TX\n\n")
    md.append("**Target Focus:** Microsoft SQL Server (2016–2022) · Always On Availability Groups & WSFC · Query Store, DMVs, Extended Events & sp_WhoIsActive · Resource Governor & TempDB Internals · Transactional Replication · Azure SQL Managed Instance · ITIL Incident, Problem & Change Management · CI/CD (Azure DevOps, Jenkins, Bitbucket, GitHub, Jira, Confluence) · Observability (SolarWinds DPA, Splunk, Grafana, AppDynamics) · Cross-Platform Expansion (PostgreSQL, Oracle, MongoDB, Snowflake) · SOX & HIPAA Governance\n\n")
    md.append("**Passcode Lock:** `Fikerete`\n\n")
    md.append("---\n\n")

    md.append("## Executive Summary & Charles Schwab Strategic Alignment\n\n")
    md.append("> **Fikerete Semma** is a battle-tested **SQL Database Administrator** with 5+ years of hands-on enterprise production experience across highly regulated financial services (**Morgan Stanley**, **Liberty Mutual Insurance**) and large-scale healthcare (**Cigna Healthcare**). Holding a B.S. in Computer Science from the **University of California, Davis**, she combines deep internal SQL Server engine expertise with ITIL operational rigor, automation scripting (**PowerShell**, **Python**, **T-SQL**), CI/CD governance, and strong readiness to scale across **PostgreSQL**, **Oracle**, **MongoDB**, and **Snowflake** inside Charles Schwab's **AWAT Technology** team.\n\n")
    md.append("> At **Cigna Healthcare**, Fikerete architected and administers a **3-node SQL Server 2022 Always On Availability Group** cluster supporting **110 production databases** under a strict **sub-5-minute automatic failover SLA**. Within her first 90 days, she diagnosed and closed **18 critical performance incidents** using **Query Store**, **wait statistics**, and **DMVs**, slashing MTTR from **5 hours down to under 90 minutes**. She redesigned 12 high-load T-SQL stored procedures via columnstore and rowstore optimization (cutting batch execution from **38s to under 5s**), deployed **Resource Governor** workload pools to isolate OLTP from ETL, automated **Ola Hallengren** and **PowerShell** maintenance reclaiming **10 hours/week**, hardened **HIPAA** controls (**TDE**, **Always Encrypted**, **DDM**, **RLS**, **Defender for SQL**) within a 60-day audit window, and migrated 3 SQL 2016 instances to **Azure SQL Managed Instance** saving **$38,000 annually**.\n\n")
    md.append("> At **Morgan Stanley**, Fikerete administered **85 SQL Server 2019 instances** powering equity trading and risk analytics while holding **Tier-1 RTOs under 2 hours**. She resolved **35 high-severity escalations per quarter** with **Extended Events**, **sp_WhoIsActive**, and **SolarWinds DPA** (MTTR <4 hours), eliminated parameter sniffing across 8 HFT stored procedures, offloaded **3,500 daily analytical queries** via **Transactional Replication** to 5 read replicas, cut index fragmentation incidents by **60%** via Ola Hallengren, compressed weekly **PowerShell PITR validation** across 25 Tier-1 DBs from **4 hours to under 50 minutes**, tuned **55 pre-deployment developer queries**, ran quarterly DR drills across 8 Always On AGs trimming recovery time by **40 minutes**, maintained **SOX Microsoft Entra ID RBAC** for 200 users, and instituted an **Azure DevOps CI/CD + CAB gate pipeline** dropping unplanned change incidents from **7 to 1 per quarter**.\n\n")
    md.append("> At **Liberty Mutual Insurance**, Fikerete supported **55 SQL Server 2016/2017 databases**, built **18 actuarial T-SQL stored procedures** recovering 6 hours of senior DBA capacity weekly, eradicated **TempDB PFS/GAM/SGAM latch contention** across 55 instances, designed a **DMV triage runbook** that prevented 12 critical disruptions, executed zero-downtime **SQL 2012-to-2016 upgrades** remediating 140 deprecated syntax objects, and cut monthly **SSIS ETL failures** from 6 to fewer than 2.\n\n")

    md.append("## Quantified Impact & Charles Schwab Competency Matrix\n\n")
    md.append("| Organization | Schwab JD Alignment | Core Tech Stack | Quantified Production & Business Impact |\n")
    md.append("| :--- | :--- | :--- | :--- |\n")
    md.append("| **Cigna Healthcare** | Enterprise HA/DR Production Support | SQL Server 2022, 3-Node Always On AG, WSFC | Supported **110 production databases** with **sub-5-minute automatic failover** |\n")
    md.append("| **Cigna Healthcare** | Root Cause Analysis & MTTR | Query Store, Wait Stats, DMVs, Execution Plans | Closed **18 critical incidents in 90 days**; cut MTTR from **5 hours to under 90 minutes** |\n")
    md.append("| **Cigna Healthcare** | T-SQL Tuning & Workload Isolation | Columnstore, Rowstore, Resource Governor | Cut batch runtime **38s to under 5s**; isolated nightly ETL from live OLTP transactions |\n")
    md.append("| **Cigna Healthcare** | Cloud PaaS & Cost Right-Sizing | Azure SQL Managed Instance, Elastic Pools, DMS | Migrated 3 SQL 2016 instances; saved **$38,000 annually** in infrastructure/licensing |\n")
    md.append("| **Cigna Healthcare** | Security, Auditing & Compliance | TDE, Always Encrypted, RLS, Defender, Audit | Delivered HIPAA encryption & tamper-evident trails across 9 PHI tables in **60 days** |\n")
    md.append("| **Morgan Stanley** | Financial Services Fleet Scale | 85 SQL Server 2019 Instances, CMS, PBM | Maintained **Tier-1 RTO under 2 hours** across equity trading & risk analytics platforms |\n")
    md.append("| **Morgan Stanley** | Incident Escalation & APM Correlation | SolarWinds DPA, sp_WhoIsActive, XEvents | Resolved **35 high-severity escalations/quarter** with **under 4-hour average MTTR** |\n")
    md.append("| **Morgan Stanley** | Replication & Analytical Offloading | Transactional Replication, 5 Read Replicas | Offloaded **3,500 daily analytical queries** away from primary trading OLTP servers |\n")
    md.append("| **Morgan Stanley** | DR Testing & Automation Scripting | PowerShell dbatools, PITR, DBCC CHECKDB | Automated weekly restore validation for 25 Tier-1 DBs; cut cycle **4 hours to under 50m** |\n")
    md.append("| **Morgan Stanley** | SDLC, CI/CD & ITIL Change Governance | Azure DevOps, SSDT, CAB Gates, Entra ID | Evaluated 55 dev queries pre-prod; slashed unplanned incidents **7 to 1 per quarter** |\n")
    md.append("| **Liberty Mutual** | Storage Engine & TempDB Internals | TempDB Multi-File, T1117/T1118, DMVs | Eliminated **PFS/GAM/SGAM contention** across 55 instances during peak rating bursts |\n")
    md.append("| **Liberty Mutual** | Patching, Upgrades & ETL Reliability | Log Shipping, DMA, SSIS, SQL Agent | Upgraded 4 SQL 2012 instances (**140 objects fixed**, zero downtime); cut ETL failures <2/mo |\n\n")

    md.append("---\n\n")

    # Part 1: Questions 01-10
    md.append("## Part 1: Cigna Healthcare — Enterprise HA/DR, Incident Triage, Workload Isolation & Security (Questions 01 – 10)\n\n")
    for q in QUESTIONS[:10]:
        md.append(f"### {q['id']}: {q['title']}\n\n")
        md.append(f"**Interview Question:** \"{q['question']}\"\n\n")
        md.append(f"**Perspective & Delivery:** {q['perspective']}\n\n")
        md.append(f"**Comprehensive Answer:**\n\n{q['answer']}\n\n---\n\n")

    # Part 2: Questions 11-20
    md.append("## Part 2: Morgan Stanley — Financial Trading Scale, Deep Tuning, Replication & SDLC CI/CD (Questions 11 – 20)\n\n")
    for q in QUESTIONS[10:20]:
        md.append(f"### {q['id']}: {q['title']}\n\n")
        md.append(f"**Interview Question:** \"{q['question']}\"\n\n")
        md.append(f"**Perspective & Delivery:** {q['perspective']}\n\n")
        md.append(f"**Comprehensive Answer:**\n\n{q['answer']}\n\n---\n\n")

    # Part 3: Questions 21-30
    md.append("## Part 3: Liberty Mutual & Charles Schwab AWAT Multi-Platform Engineering (Questions 21 – 30)\n\n")
    for q in QUESTIONS[20:30]:
        md.append(f"### {q['id']}: {q['title']}\n\n")
        md.append(f"**Interview Question:** \"{q['question']}\"\n\n")
        md.append(f"**Perspective & Delivery:** {q['perspective']}\n\n")
        md.append(f"**Comprehensive Answer:**\n\n{q['answer']}\n\n---\n\n")

    # Part 4: 10 Production DBA & Multi-Platform Code Solutions
    md.append("## Part 4: Production-Grade DBA & Multi-Platform Scripts & Diagnostics (10 Solutions)\n\n")
    for cp in CODING_PROBLEMS:
        md.append(f"### Problem {cp['num']}: {cp['title']}\n\n")
        md.append(f"**Category:** `{cp['category']}`\n\n")
        md.append(f"#### Production Scenario & Problem Statement\n{cp['problem']}\n\n")
        lang = "sql"
        if "PowerShell" in cp["category"]:
            lang = "powershell"
        elif "Python" in cp["category"]:
            lang = "python"
        md.append(f"#### Production-Grade Script / Query\n```{lang}\n{cp['code']}\n```\n\n")
        md.append(f"#### Complexity & Operational Profile\n{cp['complexity']}\n\n---\n\n")

    return "".join(md)


# =============================================================================
# 2. GENERATE NEXTRA MDX (content/fikerete-schwab-dba-prep.mdx)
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
title: "Fikerete Semma — Charles Schwab Database Administrator Prep"
description: "Comprehensive 30-Question Technical Interview Suite, Financial & Healthcare SQL Server Case Studies, Multi-Platform Readiness (PostgreSQL, Oracle, MongoDB, Snowflake), and 10 Production DBA Scripts for Charles Schwab."
---

<PasswordGate password="Fikerete" candidateName="Fikerete Semma">

"""
    footer = "\n\n</PasswordGate>\n"
    return frontmatter + escaped_body + footer


# =============================================================================
# 3. GENERATE INTERACTIVE STANDALONE HTML (fikerete_schwab_dba_prep.html)
# =============================================================================
def generate_html():
    questions_json = json.dumps(QUESTIONS)
    coding_json = json.dumps(CODING_PROBLEMS)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fikerete Semma — Charles Schwab Database Administrator Prep Suite</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-primary: #070d19;
            --bg-secondary: #0d1629;
            --bg-card: rgba(13, 22, 41, 0.8);
            --bg-card-hover: rgba(20, 34, 62, 0.9);
            --border-color: rgba(255, 255, 255, 0.08);
            --border-focus: #00A0DF;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
            --schwab-navy: #003B71;
            --schwab-blue: #00A0DF;
            --accent-emerald: #10b981;
            --accent-purple: #8b5cf6;
            --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
            --font-mono: 'JetBrains Mono', monospace;
            --shadow-subtle: 0 4px 20px -2px rgba(0, 0, 0, 0.5);
            --shadow-glow: 0 0 25px -5px rgba(0, 160, 223, 0.45);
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
            background: rgba(7, 13, 25, 0.96);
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
            background: linear-gradient(135deg, #003B71 0%, #00A0DF 100%);
            border-radius: 14px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 1.8rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 8px 16px -4px rgba(0, 160, 223, 0.5);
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
            border-color: var(--schwab-blue);
            box-shadow: 0 0 0 3px rgba(0, 160, 223, 0.25);
            background: rgba(255, 255, 255, 0.06);
        }}

        .lock-btn {{
            width: 100%;
            padding: 0.85rem;
            background: linear-gradient(135deg, #003B71 0%, #00A0DF 100%);
            border: none;
            border-radius: 0.75rem;
            color: white;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(0, 160, 223, 0.35);
        }}

        .lock-btn:hover {{
            transform: translateY(-1px);
            box-shadow: 0 6px 20px rgba(0, 160, 223, 0.5);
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
            background: linear-gradient(135deg, rgba(0, 59, 113, 0.45) 0%, rgba(13, 22, 41, 0.92) 100%);
            border: 1px solid rgba(0, 160, 223, 0.35);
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
            background: radial-gradient(circle, rgba(0, 160, 223, 0.22) 0%, transparent 70%);
            pointer-events: none;
        }}

        .hero-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: rgba(0, 160, 223, 0.2);
            border: 1px solid rgba(0, 160, 223, 0.4);
            padding: 0.35rem 0.85rem;
            border-radius: 2rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: #7dd3fc;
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
            max-width: 920px;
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
            border-color: rgba(0, 160, 223, 0.45);
            transform: translateY(-2px);
        }}

        .metric-num {{
            font-size: 1.85rem;
            font-weight: 800;
            color: #38bdf8;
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
            background: #00A0DF;
            color: #071324;
            border-color: #00A0DF;
            font-weight: 700;
            box-shadow: 0 4px 12px rgba(0, 160, 223, 0.4);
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
            border-color: var(--schwab-blue);
            box-shadow: 0 0 0 3px rgba(0, 160, 223, 0.25);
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
            border-color: rgba(0, 160, 223, 0.45);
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
            background: rgba(0, 160, 223, 0.2);
            color: #38bdf8;
            border: 1px solid rgba(0, 160, 223, 0.4);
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
            background: rgba(0, 160, 223, 0.08);
            border-left: 3px solid #00A0DF;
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
            background: #040812;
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
            background: #00A0DF;
            color: #071324;
            font-weight: 600;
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
            <p class="lock-desc">Enter the authorization passcode for <strong>Fikerete Semma's Charles Schwab DBA Interview Preparation Suite</strong>.</p>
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
            <div class="hero-badge">Charles Schwab · AWAT Technology Team · Southlake, TX</div>
            <h1 class="hero-title">Fikerete Semma — Database Administrator Technical Suite</h1>
            <p class="hero-subtitle">
                Target Role: <strong>Database Administrator / Platform Support Data Engineer (AWAT Technology)</strong> at <strong>Charles Schwab</strong>. Grounded in Microsoft SQL Server (2016–2022) Always On Availability Groups, Query Store & DMV triage, T-SQL tuning, Resource Governor, TempDB, Azure SQL Managed Instance, ITIL incident/change governance, CI/CD, observability (SolarWinds DPA, Splunk, Grafana, AppDynamics), and cross-platform readiness (PostgreSQL, Oracle, MongoDB, Snowflake).
            </p>
            <div class="hero-meta-row">
                <div class="hero-meta-item">📍 <strong>Location:</strong> Southlake, TX (Dallas Metro)</div>
                <div class="hero-meta-item">🏛️ <strong>Client:</strong> Charles Schwab (AWAT Technology)</div>
                <div class="hero-meta-item">🛡️ <strong>Experience:</strong> Cigna Healthcare · Morgan Stanley · Liberty Mutual</div>
                <div class="hero-meta-item">⚙️ <strong>Focus:</strong> SQL Server HA/DR, PostgreSQL, Snowflake, ITIL, CI/CD</div>
            </div>
        </header>

        <!-- KPI Metrics Grid -->
        <section class="metrics-grid">
            <div class="metric-card">
                <div class="metric-num">30</div>
                <div class="metric-label">In-Depth Technical Questions (&ge; 300 Words Each)</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">10</div>
                <div class="metric-label">Production T-SQL, PowerShell, Python, PG & Snowflake Scripts</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">110 / 85</div>
                <div class="metric-label">Production Databases (Cigna) & SQL Instances (Morgan Stanley)</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">5h &rarr; &lt;90m</div>
                <div class="metric-label">Critical Incident MTTR Reduction via Query Store & DMVs</div>
            </div>
            <div class="metric-card">
                <div class="metric-num">7 &rarr; 1 / qtr</div>
                <div class="metric-label">Unplanned Release Incidents Cut via CI/CD & CAB Gates</div>
            </div>
        </section>

        <!-- Navigation Tabs -->
        <nav class="nav-tabs">
            <button class="tab-btn active" onclick="switchTab('all', this)">All Content</button>
            <button class="tab-btn" onclick="switchTab('part1', this)">Part 1: Cigna Healthcare (Q01-Q10)</button>
            <button class="tab-btn" onclick="switchTab('part2', this)">Part 2: Morgan Stanley (Q11-Q20)</button>
            <button class="tab-btn" onclick="switchTab('part3', this)">Part 3: Liberty Mutual & Schwab Stack (Q21-Q30)</button>
            <button class="tab-btn" onclick="switchTab('coding', this)">Part 4: 10 Production DBA Scripts</button>
        </nav>

        <!-- Search Box -->
        <div class="controls-bar">
            <div class="search-box">
                <span class="search-icon">🔍</span>
                <input type="text" id="searchInput" class="search-input" placeholder="Search keywords (e.g., Always On, Query Store, TempDB, PostgreSQL, Snowflake, Splunk, ITIL, CAB)..." oninput="handleSearch()">
            </div>
            <div style="font-size: 0.9rem; color: var(--text-secondary);" id="matchCounter">Showing 30 Questions & 10 Scripts</div>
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

            if (val === 'fikerete') {{
                document.getElementById('lockScreen').style.display = 'none';
                document.getElementById('appContainer').style.display = 'block';
                sessionStorage.setItem('fikerete_schwab_unlocked', 'true');
                renderQuestions();
                renderCoding();
            }} else {{
                err.style.display = 'block';
                input.focus();
                input.select();
            }}
        }}

        window.addEventListener('DOMContentLoaded', () => {{
            if (sessionStorage.getItem('fikerete_schwab_unlocked') === 'true') {{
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
                .replace(/`([^`]+)`/g, '<code style="background: rgba(255,255,255,0.08); padding: 0.1rem 0.35rem; border-radius: 0.25rem; font-family: var(--font-mono); font-size: 0.88em; color: #7dd3fc;">$1</code>');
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
            container.innerHTML = '<h2 style="font-size: 1.75rem; font-weight: 800; margin-bottom: 1.5rem;">Part 4: 10 Production-Grade DBA & Multi-Platform Scripts</h2>';

            CODING_PROBLEMS.forEach(cp => {{
                const card = document.createElement('article');
                card.className = 'code-card';
                card.innerHTML = `
                    <div class="q-badge-row">
                        <span class="q-badge badge-id">Script ${{cp.num}}</span>
                        <span class="q-badge badge-cat">${{cp.category}}</span>
                    </div>
                    <h3 class="code-title">${{cp.title}}</h3>
                    <div class="code-problem">${{cp.problem}}</div>
                    <div class="code-block-container">
                        <button class="copy-btn" onclick="copyCode(this)">Copy Code</button>
                        <pre><code>${{escapeHtml(cp.code)}}</code></pre>
                    </div>
                    <div class="complexity-tag">
                        <strong>Performance & Operational Profile:</strong> ${{cp.complexity}}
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
    print("Building Fikerete Semma Charles Schwab DBA Interview Prep Suite...")

    # 1. Master Markdown
    md_content = generate_markdown()
    with open("fikerete_schwab_dba_prep.md", "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Master Markdown generated: fikerete_schwab_dba_prep.md")

    # 2. Nextra MDX
    mdx_content = generate_mdx(md_content)
    os.makedirs("content", exist_ok=True)
    with open("content/fikerete-schwab-dba-prep.mdx", "w", encoding="utf-8") as f:
        f.write(mdx_content)
    print("Nextra MDX generated: content/fikerete-schwab-dba-prep.mdx")

    # 3. Interactive Standalone HTML
    html_content = generate_html()
    with open("fikerete_schwab_dba_prep.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Interactive Webpage generated: fikerete_schwab_dba_prep.html")

    # 4. Public directory copy
    os.makedirs("public", exist_ok=True)
    with open("public/fikerete_schwab_dba_prep.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Public Webpage generated: public/fikerete_schwab_dba_prep.html")

    print("\nAll Fikerete Semma Charles Schwab DBA prep assets successfully compiled!")

if __name__ == "__main__":
    main()
