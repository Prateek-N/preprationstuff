# -*- coding: utf-8 -*-
"""
10 Production Data Center MEP Engineering & Construction Project Controls Tools (Python)
for Mohammed Ibrahim — Amazon Data Center Construction Project Manager (Job ID: 10512647).
"""

CODING_PROBLEMS = [
    {
        "num": "01",
        "title": "Data Center Electrical Power Path, Redundancy Utilization & Voltage Drop Calculator",
        "category": "Electrical MEP · Power Path & NEC Compliance",
        "problem": (
            "Write a Python engineering model tracing a data center's electrical distribution chain from Medium Voltage (13.8kV/34.5kV) "
            "through Step-Down Transformer -> LV Switchgear (480V) -> Static Double-Conversion UPS -> PDU/RPP (415V/208V) -> Busway -> Rack PDU. "
            "Compute three-phase line current, cumulative percentage voltage drop against NEC limits (<5% total), and effective steady-state "
            "module loading across N+1, 2N, and 4N/3 distributed redundancy topologies."
        ),
        "code": r"""import math
from dataclasses import dataclass
from typing import Literal, Dict


@dataclass
class FeederSegment:
    name: str
    voltage_ll: float        # Line-to-line voltage (V)
    length_ft: float         # One-way feeder run length (ft)
    resistance_ohm_1kft: float
    reactance_ohm_1kft: float
    power_factor: float = 0.98
    parallel_sets: int = 1


def three_phase_voltage_drop_pct(load_kva: float, seg: FeederSegment) -> float:
    \"\"\"Compute 3-phase voltage drop % across a copper/aluminum feeder segment.\"\"\"
    amps = (load_kva * 1000.0) / (math.sqrt(3.0) * seg.voltage_ll)
    amps_per_set = amps / max(seg.parallel_sets, 1)
    sin_phi = math.sqrt(max(0.0, 1.0 - seg.power_factor ** 2))
    z_eff = (seg.resistance_ohm_1kft * seg.power_factor) + (seg.reactance_ohm_1kft * sin_phi)
    v_drop = math.sqrt(3.0) * amps_per_set * z_eff * (seg.length_ft / 1000.0)
    return round((v_drop / seg.voltage_ll) * 100.0, 3)


def evaluate_redundancy_utilization(
    critical_load_mw: float,
    topology: Literal["N", "N+1", "2N", "4N/3"],
    block_count: int = 4,
) -> Dict[str, float]:
    \"\"\"Calculate design steady-state utilization and stranded capacity per topology.\"\"\"
    if topology == "N":
        installed_mw = critical_load_mw
    elif topology == "N+1":
        installed_mw = critical_load_mw * ((block_count + 1) / block_count)
    elif topology == "2N":
        installed_mw = critical_load_mw * 2.0
    elif topology == "4N/3":
        # 4 distributed blocks carrying load normally at max 75% loading
        installed_mw = critical_load_mw * (4.0 / 3.0)
    else:
        raise ValueError(f"Unsupported topology: {topology}")

    steady_utilization_pct = round((critical_load_mw / installed_mw) * 100.0, 2)
    return {
        "critical_load_mw": critical_load_mw,
        "installed_capacity_mw": round(installed_mw, 2),
        "steady_state_utilization_pct": steady_utilization_pct,
        "nec_max_end_to_end_vdrop_limit_pct": 5.0,
    }


if __name__ == "__main__":
    # Example 2,000 kVA power block chain
    segments = [
        FeederSegment("MV Switchgear -> Transformer", 13800, 450, 0.085, 0.042, parallel_sets=1),
        FeederSegment("Transformer -> LV Switchgear", 480, 120, 0.025, 0.031, parallel_sets=4),
        FeederSegment("UPS Output -> PDU/RPP", 480, 220, 0.032, 0.033, parallel_sets=2),
        FeederSegment("PDU -> Overhead Busway/rPDU", 415, 160, 0.048, 0.035, parallel_sets=1),
    ]
    total_vd = sum(three_phase_voltage_drop_pct(2000.0, s) for s in segments)
    print(f"Total Cumulative Power Path Voltage Drop: {total_vd:.2f}% (NEC Target <= 5.0%)")
    print("4N/3 Distributed Redundancy Profile (12 MW IT):", evaluate_redundancy_utilization(12.0, "4N/3"))""",
        "complexity": "Time Complexity: O(S) over S power-path feeder segments (instant design verification). Space Complexity: O(1)."
    },
    {
        "num": "02",
        "title": "Mechanical Cooling Load (1 MW+ IT), Airflow CFM & Low Delta-T Plant De-Rating Calculator",
        "category": "Mechanical MEP · Cooling Math & Hydronics",
        "problem": (
            "Write a Python thermal calculator converting any IT load in MW (e.g., 1 MW -> ~284.3 tons) into BTU/hr, "
            "required CRAH airflow CFM via Q = 1.08 * CFM * dT_air, chilled-water flow GPM via Q = 500 * GPM * dT_water, "
            "and demonstrating how 'Low Delta-T Syndrome' (e.g., water delta-T collapsing from 12°F to 6°F) forces excess chillers/pumps online."
        ),
        "code": r"""from typing import Dict


def compute_cooling_plant_requirements(
    it_load_mw: float,
    air_delta_t_f: float = 20.0,
    design_chw_delta_t_f: float = 12.0,
    actual_chw_delta_t_f: float = 12.0,
    ups_heat_loss_pct: float = 0.04,
) -> Dict[str, float]:
    \"\"\"Calculate cooling tonnage, air CFM, chilled-water GPM, and Low Delta-T pump penalty.\"\"\"
    total_heat_kw = (it_load_mw * 1000.0) * (1.0 + ups_heat_loss_pct)
    total_btu_hr = total_heat_kw * 3412.14
    cooling_tons = total_btu_hr / 12000.0

    # Sensible airflow equation: Q (BTU/hr) = 1.08 * CFM * dT_air
    required_airflow_cfm = total_btu_hr / (1.08 * air_delta_t_f)

    # Hydronic equation: Q (BTU/hr) = 500 * GPM * dT_water
    design_chw_gpm = total_btu_hr / (500.0 * design_chw_delta_t_f)
    actual_chw_gpm = total_btu_hr / (500.0 * actual_chw_delta_t_f)

    flow_inflation_factor = actual_chw_gpm / design_chw_gpm
    # Affinity laws: Pump power scales roughly with the cube of flow ratio
    pump_power_penalty_ratio = flow_inflation_factor ** 3

    return {
        "it_load_mw": it_load_mw,
        "total_heat_btu_hr": round(total_btu_hr, 1),
        "cooling_tons": round(cooling_tons, 2),
        "required_airflow_cfm": round(required_airflow_cfm, 0),
        "design_chw_gpm": round(design_chw_gpm, 1),
        "actual_chw_gpm": round(actual_chw_gpm, 1),
        "low_delta_t_flow_multiplier": round(flow_inflation_factor, 2),
        "pump_power_penalty_x": round(pump_power_penalty_ratio, 2),
    }


if __name__ == "__main__":
    print("1 MW Baseline (Design 12F CHW dT):", compute_cooling_plant_requirements(1.0, 20.0, 12.0, 12.0, 0.0))
    print("Low Delta-T Syndrome (6F Actual CHW dT):", compute_cooling_plant_requirements(1.0, 20.0, 12.0, 6.0, 0.04))""",
        "complexity": "Time Complexity: O(1) closed-form thermodynamic computation. Space Complexity: O(1)."
    },
    {
        "num": "03",
        "title": "Standby Diesel Generator Sizing, Altitude/Ambient Derating & 72-Hour Fuel Autonomy Estimator",
        "category": "Electrical MEP · Backup Power & Fuel Systems",
        "problem": (
            "Write a Python generator sizing verifier that applies ISO 8528 site altitude and summer ambient temperature "
            "derating factors, computes mechanical motor starting step-load surge + continuous IT/UPS running loads, checks "
            "maximum transient voltage dip tolerance, and calculates required bulk diesel tank volume (gallons) for 72-hour autonomy."
        ),
        "code": r"""from typing import Dict


def size_standby_generator_and_fuel(
    continuous_it_kw: float,
    continuous_mech_kw: float,
    largest_step_motor_kw: float,
    altitude_ft: float = 1200.0,
    ambient_temp_f: float = 104.0,
    autonomy_hours: float = 72.0,
    generator_nameplate_kw: float = 3000.0,
    fuel_burn_gal_per_kwh: float = 0.072,
) -> Dict[str, object]:
    \"\"\"Verify generator capacity after site derating, step-load margin, and 72h fuel storage.\"\"\"
    # Typical ISO derate approximations: ~3% per 1000ft above 1000ft, ~2% per 10F above 85F
    alt_derate_pct = max(0.0, ((altitude_ft - 1000.0) / 1000.0) * 0.03)
    temp_derate_pct = max(0.0, ((ambient_temp_f - 85.0) / 10.0) * 0.02)
    derated_capacity_kw = generator_nameplate_kw * (1.0 - alt_derate_pct - temp_derate_pct)

    total_running_kw = continuous_it_kw + continuous_mech_kw
    # Starting a large chiller/pump motor creates ~2.5x - 3.0x locked-rotor/VFD step surge factor
    peak_step_demand_kw = total_running_kw + (largest_step_motor_kw * 2.5)

    loading_pct = (total_running_kw / derated_capacity_kw) * 100.0
    total_fuel_gallons = total_running_kw * fuel_burn_gal_per_kwh * autonomy_hours
    # Account for 10% unusable tank heel/expansion safety margin
    gross_tank_sizing_gal = total_fuel_gallons / 0.90

    return {
        "nameplate_kw": generator_nameplate_kw,
        "site_derated_kw": round(derated_capacity_kw, 1),
        "running_load_kw": round(total_running_kw, 1),
        "steady_loading_pct": round(loading_pct, 1),
        "peak_step_load_kw": round(peak_step_demand_kw, 1),
        "passes_running_and_step": total_running_kw <= derated_capacity_kw and peak_step_demand_kw <= derated_capacity_kw * 1.15,
        "required_gross_fuel_gal_72h": round(gross_tank_sizing_gal, 0),
    }


if __name__ == "__main__":
    print(size_standby_generator_and_fuel(
        continuous_it_kw=1800, continuous_mech_kw=480, largest_step_motor_kw=220,
        altitude_ft=1500, ambient_temp_f=108, autonomy_hours=72
    ))""",
        "complexity": "Time Complexity: O(1) deterministic engineering validation. Space Complexity: O(1)."
    },
    {
        "num": "04",
        "title": "Primavera P6 Critical Path Method (CPM) Forward/Backward Pass & Float Analyzer",
        "category": "Project Controls · Schedule Management & CPM",
        "problem": (
            "Write a Python CPM scheduler implementing forward pass (Early Start / Early Finish), backward pass "
            "(Late Start / Late Finish), Total Float, and Free Float across Finish-to-Start WBS construction activities "
            "(foundations, switchgear rigging, chilled-water piping, hydrotesting, L1-L5 commissioning), outputting the exact Critical Path."
        ),
        "code": r"""from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Activity:
    id: str
    name: str
    duration: int
    preds: List[str]
    es: int = 0
    ef: int = 0
    ls: int = 0
    lf: int = 0
    total_float: int = 0
    free_float: int = 0


def run_cpm(activities: List[Activity]) -> Dict[str, Activity]:
    \"\"\"Execute Forward Pass, Backward Pass, Total Float, and Free Float.\"\"\"
    acts = {a.id: a for a in activities}
    succs = defaultdict(list)
    in_degree = {a.id: len(a.preds) for a in activities}

    for a in activities:
        for p in a.preds:
            succs[p].append(a.id)

    # Topological Sort (Kahn's Algorithm)
    q = deque([aid for aid, deg in in_degree.items() if deg == 0])
    topo_order = []
    while q:
        curr = q.popleft()
        topo_order.append(curr)
        for nxt in succs[curr]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                q.append(nxt)

    # Forward Pass: ES = max(EF of predecessors), EF = ES + duration
    for aid in topo_order:
        a = acts[aid]
        a.es = max((acts[p].ef for p in a.preds), default=0)
        a.ef = a.es + a.duration

    project_finish = max(a.ef for a in acts.values())

    # Backward Pass: LF = min(LS of successors), LS = LF - duration
    for aid in reversed(topo_order):
        a = acts[aid]
        a.lf = min((acts[s].ls for s in succs[aid]), default=project_finish)
        a.ls = a.lf - a.duration
        a.total_float = a.lf - a.ef
        min_succ_es = min((acts[s].es for s in succs[aid]), default=project_finish)
        a.free_float = min_succ_es - a.ef

    return acts


if __name__ == "__main__":
    wbs = [
        Activity("A", "Foundations & Crowned Slab", 20, []),
        Activity("B", "MV Switchgear Procurement & Rig", 45, ["A"]),
        Activity("C", "Chilled-Water Piping & CRAHs", 30, ["A"]),
        Activity("D", "Hydrotesting & Flushing", 10, ["C"]),
        Activity("E", "L3 Pre-Energization & L4 Functional", 15, ["B", "D"]),
        Activity("F", "L5 Black-Building IST & RFS", 10, ["E"]),
    ]
    res = run_cpm(wbs)
    critical = [a.id for a in res.values() if a.total_float == 0]
    for a in res.values():
        print(f"{a.id} ({a.name}): ES={a.es}, EF={a.ef}, LS={a.ls}, LF={a.lf}, TF={a.total_float}, FF={a.free_float}")
    print("Critical Path:", " -> ".join(critical))""",
        "complexity": "Time Complexity: O(V + E) topological DAG traversal where V is WBS activities and E is logical dependencies. Space Complexity: O(V + E)."
    },
    {
        "num": "05",
        "title": "Earned Value Management (EVM) Cost/Schedule Variance & EAC Forecast Engine",
        "category": "Cost Controls · GMP / Lump Sum Forecasting",
        "problem": (
            "Write a Python Earned Value Management engine tracking Planned Value (PV), Earned Value (EV), and Actual Cost (AC) "
            "across construction trade packages (Civil, Electrical, Mechanical, Low-Voltage/BMS), computing SPI, CPI, Estimate at Completion "
            "(EAC), Variance at Completion (VAC), and To-Complete Performance Index (TCPI) to flag budget/schedule overrun packages."
        ),
        "code": r"""from typing import Dict, List


def analyze_evm_packages(packages: List[Dict[str, float]]) -> List[Dict[str, object]]:
    \"\"\"Compute SPI, CPI, EAC, VAC, and TCPI across data center work packages.\"\"\"
    reports = []
    for pkg in packages:
        bac = pkg["bac"]   # Budget at Completion ($)
        pv = pkg["pv"]     # Planned Value ($)
        ev = pkg["ev"]     # Earned Value ($)
        ac = pkg["ac"]     # Actual Cost ($)

        spi = ev / pv if pv else 1.0
        cpi = ev / ac if ac else 1.0
        # Standard CPI-based EAC projection; alternative composite SPI*CPI for tight schedules
        eac_cpi = bac / cpi if cpi else bac
        vac = bac - eac_cpi
        remaining_work = bac - ev
        remaining_funds = bac - ac
        tcpi = remaining_work / remaining_funds if remaining_funds > 0 else float("inf")

        status = "ON_TRACK"
        if cpi < 0.92 or spi < 0.92:
            status = "CRITICAL_RECOVERY_REQUIRED"
        elif cpi < 0.98 or spi < 0.98:
            status = "WATCH_VARIANCE"

        reports.append({
            "package": pkg["name"],
            "spi": round(spi, 3),
            "cpi": round(cpi, 3),
            "eac_projected": round(eac_cpi, 2),
            "vac_delta": round(vac, 2),
            "tcpi_required": round(tcpi, 3),
            "status": status,
        })
    return reports


if __name__ == "__main__":
    sample = [
        {"name": "MV/LV Electrical Package", "bac": 42000000, "pv": 25000000, "ev": 23500000, "ac": 26100000},
        {"name": "Chilled Water & CRAH Mechanical", "bac": 31000000, "pv": 18000000, "ev": 18400000, "ac": 17900000},
    ]
    for r in analyze_evm_packages(sample):
        print(r)""",
        "complexity": "Time Complexity: O(P) over P work packages (< 1ms). Space Complexity: O(P)."
    },
    {
        "num": "06",
        "title": "15-Minute Change Order (CO) Contractor Estimate Triage & Audit Engine",
        "category": "Commercial Management · Change Order Governance",
        "problem": (
            "Write a Python commercial auditor designed to benchmark a contractor's Change Order proposal line-by-line against "
            "independent should-cost quantities, contracted union/prevailing wage rates, and max allowable OH&P percentages (e.g., 15% cap). "
            "Output a clear decision recommendation ('APPROVE', 'CONDITIONAL_PUSHBACK', 'REJECT') within seconds."
        ),
        "code": r"""from typing import Dict, List


def audit_change_order(
    co_id: str,
    in_base_scope: bool,
    timely_notice_filed: bool,
    contractor_items: List[Dict[str, float]],
    independent_rates: Dict[str, Dict[str, float]],
    max_ohp_pct: float = 0.15,
    claimed_ohp_pct: float = 0.15,
) -> Dict[str, object]:
    \"\"\"Audit contractor Change Order for entitlement, quantity delta, labor inflation & OH&P caps.\"\"\"
    if in_base_scope:
        return {"co_id": co_id, "decision": "REJECT", "reason": "Covered under baseline IFC contract scope."}

    disallowed_findings = []
    contractor_direct_total = 0.0
    independent_direct_total = 0.0

    for item in contractor_items:
        code = item["code"]
        c_cost = item["qty"] * item["unit_rate"]
        contractor_direct_total += c_cost

        ref = independent_rates.get(code)
        if not ref:
            disallowed_findings.append(f"Unverified cost code: {code}")
            independent_direct_total += c_cost
            continue

        should_cost = ref["qty"] * ref["unit_rate"]
        independent_direct_total += should_cost
        if item["qty"] > ref["qty"] * 1.05:
            disallowed_findings.append(f"{code}: Contractor qty {item['qty']} exceeds takeoff {ref['qty']}")
        if item["unit_rate"] > ref["unit_rate"] * 1.05:
            disallowed_findings.append(f"{code}: Unit rate ${item['unit_rate']} > contracted ${ref['unit_rate']}")

    c_total = contractor_direct_total * (1.0 + claimed_ohp_pct)
    should_total = independent_direct_total * (1.0 + min(claimed_ohp_pct, max_ohp_pct))
    variance = c_total - should_total

    if not timely_notice_filed:
        disallowed_findings.append("Late contractual notice flag — verify RFI/directive timestamp.")

    decision = "APPROVE" if (not disallowed_findings and variance <= 500) else "CONDITIONAL_PUSHBACK"
    return {
        "co_id": co_id,
        "decision": decision,
        "contractor_claimed": round(c_total, 2),
        "independent_should_cost": round(should_total, 2),
        "overcharge_savings": round(max(0.0, variance), 2),
        "audit_flags": disallowed_findings,
    }


if __name__ == "__main__":
    c_bid = [{"code": "CONDUIT_4IN_EMT", "qty": 1400, "unit_rate": 48.0}, {"code": "JOURNEYMAN_HR", "qty": 120, "unit_rate": 145.0}]
    ind_ref = {"CONDUIT_4IN_EMT": {"qty": 1150, "unit_rate": 42.0}, "JOURNEYMAN_HR": {"qty": 95, "unit_rate": 118.0}}
    print(audit_change_order("CO-418", False, True, c_bid, ind_ref, max_ohp_pct=0.15, claimed_ohp_pct=0.22))""",
        "complexity": "Time Complexity: O(M) over M line items in the Change Order proposal. Space Complexity: O(M)."
    },
    {
        "num": "07",
        "title": "Level 1 Through Level 5 Commissioning (Cx) & Black-Building IST Readiness Gate Tracker",
        "category": "Commissioning · L1-L5 Governance & RFS Handover",
        "problem": (
            "Write a Python commissioning state machine enforcing sequential progression from L1 (Factory Witness) -> "
            "L2 (Torque/QA Walkdown) -> L3 (Megger/Hydrotest/Startup) -> L4 (Component Functional Test) -> L5 (Black-Building IST). "
            "Prevent any asset from advancing to the next stage if blocking NCRs or prerequisite checks remain open."
        ),
        "code": r"""from typing import Dict, List


STAGE_ORDER = ["L1_FWT", "L2_INSTALL_QA", "L3_PRE_ENERGIZE", "L4_FUNCTIONAL", "L5_IST_RFS"]


class CommissioningAssetTracker:
    \"\"\"Enforce gated progression across L1-L5 Data Center Commissioning stages.\"\"\"

    def __init__(self) -> None:
        self.assets: Dict[str, Dict[str, object]] = {}

    def register_asset(self, tag: str, system_type: str) -> None:
        self.assets[tag] = {
            "system_type": system_type,
            "completed_stages": set(),
            "open_ncrs": [],
        }

    def log_ncr(self, tag: str, ncr_id: str) -> None:
        self.assets[tag]["open_ncrs"].append(ncr_id)

    def close_ncr(self, tag: str, ncr_id: str) -> None:
        ncrs: List[str] = self.assets[tag]["open_ncrs"]
        if ncr_id in ncrs:
            ncrs.remove(ncr_id)

    def advance_stage(self, tag: str, target_stage: str) -> str:
        asset = self.assets[tag]
        idx = STAGE_ORDER.index(target_stage)
        if idx > 0 and STAGE_ORDER[idx - 1] not in asset["completed_stages"]:
            return f"BLOCKED: {tag} cannot enter {target_stage}; {STAGE_ORDER[idx - 1]} incomplete."
        if idx >= 2 and asset["open_ncrs"]:
            return f"BLOCKED: {tag} has open NCR(s) {asset['open_ncrs']} blocking energization/testing."

        asset["completed_stages"].add(target_stage)
        return f"APPROVED: {tag} certified complete for {target_stage}."


if __name__ == "__main__":
    cx = CommissioningAssetTracker()
    cx.register_asset("UPS-A1", "Critical Power")
    print(cx.advance_stage("UPS-A1", "L1_FWT"))
    cx.log_ncr("UPS-A1", "NCR-092: Missing busbar torque stripe")
    print(cx.advance_stage("UPS-A1", "L2_INSTALL_QA"))
    print(cx.advance_stage("UPS-A1", "L3_PRE_ENERGIZE"))  # Blocked by open NCR
    cx.close_ncr("UPS-A1", "NCR-092: Missing busbar torque stripe")
    print(cx.advance_stage("UPS-A1", "L3_PRE_ENERGIZE"))""",
        "complexity": "Time Complexity: O(1) per asset gate transition check. Space Complexity: O(A) for A tracked MEP equipment tags."
    },
    {
        "num": "08",
        "title": "Navisworks / BIM Multi-Discipline Clash Risk Scorer & Critical-Path Prioritizer",
        "category": "BIM Coordination · Navisworks & Field Engineering",
        "problem": (
            "When Navisworks flags hundreds of structural-MEP collisions across data halls and mechanical galleries, field PMs "
            "must resolve critical clashes first. Write a Python prioritizer scoring each BIM clash by zone critical-path float, "
            "discipline severity (MV Conduit / Structural Steel / Chilled Water Mains), and fabrication lead-time penalty."
        ),
        "code": r"""from typing import Dict, List


DISCIPLINE_WEIGHTS = {
    "STRUCTURAL_SLAB_BEAM": 10,
    "MV_CONDUIT_BUSWAY": 9,
    "CHW_MAIN_HEADER": 8,
    "CLEAN_AGENT_FIRE": 7,
    "LOW_VOLTAGE_TRAY": 4,
}


def prioritize_bim_clashes(clashes: List[Dict[str, object]]) -> List[Dict[str, object]]:
    \"\"\"Rank Navisworks clashes by critical-path float urgency, trade severity & lead impact.\"\"\"
    scored = []
    for c in clashes:
        w1 = DISCIPLINE_WEIGHTS.get(c["disc_a"], 5)
        w2 = DISCIPLINE_WEIGHTS.get(c["disc_b"], 5)
        float_days = max(0, int(c["zone_float_days"]))
        float_urgency = 30.0 / (float_days + 1.0)
        prefab_penalty = 15.0 if c.get("blocks_prefab_spool") else 0.0

        priority_score = round((w1 + w2) + float_urgency + prefab_penalty, 2)
        scored.append({**c, "priority_score": priority_score})

    return sorted(scored, key=lambda x: x["priority_score"], reverse=True)


if __name__ == "__main__":
    sample_clashes = [
        {"id": "CL-101", "disc_a": "LOW_VOLTAGE_TRAY", "disc_b": "CLEAN_AGENT_FIRE", "zone_float_days": 18, "blocks_prefab_spool": False},
        {"id": "CL-104", "disc_a": "STRUCTURAL_SLAB_BEAM", "disc_b": "MV_CONDUIT_BUSWAY", "zone_float_days": 1, "blocks_prefab_spool": True},
        {"id": "CL-108", "disc_a": "CHW_MAIN_HEADER", "disc_b": "MV_CONDUIT_BUSWAY", "zone_float_days": 4, "blocks_prefab_spool": True},
    ]
    for item in prioritize_bim_clashes(sample_clashes):
        print(item)""",
        "complexity": "Time Complexity: O(C log C) sorting C BIM clash records (< 5ms for 1,000 clashes). Space Complexity: O(C)."
    },
    {
        "num": "09",
        "title": "ASHRAE TC 9.9 Thermal Compliance, PUE & Free-Cooling Economizer Hours Evaluator",
        "category": "Sustainability & Mechanical · ASHRAE TC 9.9 / PUE / WUE",
        "problem": (
            "Write a Python thermal envelope & PUE analyzer checking hourly ambient/supply telemetry against ASHRAE TC 9.9 "
            "Recommended (64.4°F–80.6°F) and Class A1 Allowable (59°F–89.6°F) envelopes, quantifying annual free-cooling "
            "economizer hours unlocked by widening supply setpoints and computing facility PUE and WUE metrics."
        ),
        "code": r"""from typing import Dict, List


def evaluate_ashrae_and_pue(
    hourly_outside_temp_f: List[float],
    it_power_kw: float,
    total_facility_power_kw: float,
    annual_cooling_water_liters: float,
    economizer_threshold_f: float = 68.0,
) -> Dict[str, object]:
    \"\"\"Assess economizer free-cooling capture, ASHRAE compliance, PUE, and WUE.\"\"\"
    free_cooling_hours = sum(1 for t in hourly_outside_temp_f if t <= economizer_threshold_f)
    total_hours = max(len(hourly_outside_temp_f), 1)
    economizer_capture_pct = (free_cooling_hours / total_hours) * 100.0

    # PUE = Total Facility Power / IT Equipment Power
    pue = total_facility_power_kw / it_power_kw
    # WUE (Liters / kWh) = Annual Water Used / Annual IT Energy (kWh)
    annual_it_kwh = it_power_kw * 8760.0
    wue = annual_cooling_water_liters / annual_it_kwh

    return {
        "pue": round(pue, 3),
        "wue_l_per_kwh": round(wue, 3),
        "economizer_threshold_f": economizer_threshold_f,
        "free_cooling_hours_sample": free_cooling_hours,
        "economizer_capture_pct": round(economizer_capture_pct, 1),
        "ashrae_a1_max_supply_f": 89.6,
    }


if __name__ == "__main__":
    temps = [48, 54, 61, 67, 74, 82, 88, 63, 55]
    print("Standard Setpoint (65F):", evaluate_ashrae_and_pue(temps, 10000, 12800, 35000000, 65.0))
    print("Widened Envelope (72F):", evaluate_ashrae_and_pue(temps, 10000, 12100, 22000000, 72.0))""",
        "complexity": "Time Complexity: O(H) over H weather telemetry intervals. Space Complexity: O(1)."
    },
    {
        "num": "10",
        "title": "Subcontractor Daily Performance (PPC), Manpower Variance & Safety Compliance Scorecard",
        "category": "Field Execution · GC Management & Safety Metrics",
        "problem": (
            "Write a Python daily contractor performance scorecard calculating Percent Plan Complete (PPC), actual vs. planned "
            "craft headcount ratio, open NCR aging, and safety leading/lagging compliance across subcontractors in Procore/Hammertech."
        ),
        "code": r"""from typing import Dict, List


def score_subcontractors(records: List[Dict[str, object]]) -> List[Dict[str, object]]:
    \"\"\"Compute daily/weekly contractor accountability scores across schedule, quality & safety.\"\"\"
    scorecards = []
    for r in records:
        ppc_pct = (r["tasks_completed"] / max(r["tasks_committed"], 1)) * 100.0
        manpower_ratio = r["actual_headcount"] / max(r["planned_headcount"], 1)
        safety_ratio = r["jha_safety_audits_passed"] / max(r["jha_safety_audits_total"], 1)

        risk_flag = "GREEN"
        if r["critical_safety_violations"] > 0 or ppc_pct < 70.0 or manpower_ratio < 0.80:
            risk_flag = "RED_INTERVENTION"
        elif ppc_pct < 85.0 or r["overdue_ncrs"] > 2:
            risk_flag = "YELLOW_COACHING"

        scorecards.append({
            "trade": r["trade_name"],
            "ppc_pct": round(ppc_pct, 1),
            "manpower_attainment_pct": round(manpower_ratio * 100.0, 1),
            "safety_jha_compliance_pct": round(safety_ratio * 100.0, 1),
            "overdue_ncrs": r["overdue_ncrs"],
            "status": risk_flag,
        })
    return scorecards


if __name__ == "__main__":
    daily_logs = [
        {"trade_name": "HV/LV Electrical", "tasks_committed": 20, "tasks_completed": 18, "planned_headcount": 85, "actual_headcount": 84, "jha_safety_audits_total": 10, "jha_safety_audits_passed": 10, "critical_safety_violations": 0, "overdue_ncrs": 1},
        {"trade_name": "Hydronic Mechanical", "tasks_committed": 15, "tasks_completed": 9, "planned_headcount": 60, "actual_headcount": 42, "jha_safety_audits_total": 8, "jha_safety_audits_passed": 7, "critical_safety_violations": 1, "overdue_ncrs": 4},
    ]
    for s in score_subcontractors(daily_logs):
        print(s)""",
        "complexity": "Time Complexity: O(T) over T active site trade packages. Space Complexity: O(T)."
    },
]
