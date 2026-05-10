from __future__ import annotations

import json


def render_markdown(lines: list[str]) -> str:
    rendered: list[str] = []

    for line in lines:
        if line.startswith("#") and rendered and rendered[-1] != "":
            rendered.append("")

        rendered.append(line)

        if line.startswith("#"):
            rendered.append("")

    cleaned: list[str] = []
    for line in rendered:
        if line == "" and cleaned and cleaned[-1] == "":
            continue
        cleaned.append(line)

    return "\n".join(cleaned).strip() + "\n"


def build_quality_report(metrics: dict, output_path) -> None:
    capability = metrics["capability"]
    signals = metrics["spc_signals"]
    top_defects = metrics["top_defects"]
    machine_rows = metrics.get("machine_summary", [])
    operator_rows = metrics.get("operator_summary", [])
    lowest_cpk_machine = min(machine_rows, key=lambda row: row["cpk"]) if machine_rows else None
    highest_defect_machine = max(machine_rows, key=lambda row: row["defect_count"]) if machine_rows else None

    lines = [
        "# Manufacturing Quality Report",
        "",
        "## Executive Summary",
        "",
        f"The simulated process produced {metrics['record_count']:,} observations across {metrics['date_count']} production days. "
        f"The process mean was {capability['mean']:.4f} with an estimated sigma of {capability['sigma']:.4f}. "
        f"Cp was {capability['cp']:.2f} and Cpk was {capability['cpk']:.2f}, indicating a process that is close to capable but still affected by centering and drift risk.",
        "",
        "## Manufacturing Insights",
        "",
        f"- The process achieved Cp = {capability['cp']:.2f} and Cpk = {capability['cpk']:.2f}, suggesting that the process variation is close to acceptable but the process is not perfectly centered.",
        "- Mean-shift signals appeared in the later production period, which may indicate equipment wear, tool drift, or setup change.",
        "- Scratch, Dimension and Surface defects accounted for the majority of observed defects, so improvement work should start from surface handling and dimensional control.",
        "- Machine-level comparison should be used to identify whether one machine contributes disproportionately to yield loss or dimensional shift.",
        "",
        "## Capability Metrics",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| LSL | {capability['lsl']:.3f} |",
        f"| USL | {capability['usl']:.3f} |",
        f"| Mean | {capability['mean']:.4f} |",
        f"| Sigma | {capability['sigma']:.4f} |",
        f"| Cp | {capability['cp']:.2f} |",
        f"| Cpk | {capability['cpk']:.2f} |",
        "",
        "## SPC Signals",
        "",
        f"- Out-of-control points: {signals['out_of_control_points']}",
        f"- Sustained trend signals: {signals['trend_signals']}",
        f"- Mean-shift signals: {signals['mean_shift_signals']}",
        "",
        "## Top Defect Categories",
        "",
        "| Defect Type | Count | Cumulative % |",
        "|---|---:|---:|",
    ]

    for row in top_defects:
        lines.append(f"| {row['defect_type']} | {row['count']} | {row['cum_pct']:.1f}% |")

    lines.extend(
        [
            "",
            "## Machine-Level Root Cause Analysis",
            "",
        ]
    )

    if lowest_cpk_machine and highest_defect_machine:
        lines.extend(
            [
                f"Machine {lowest_cpk_machine['machine_id']} showed a higher dimensional offset and lower Cpk ({lowest_cpk_machine['cpk']:.2f}), which suggests that fixture calibration, tool wear, or machine-specific setup variation should be investigated first.",
                "",
                f"Machine {highest_defect_machine['machine_id']} produced the highest defect count ({highest_defect_machine['defect_count']} defects), making it a good starting point for root-cause analysis.",
                "",
            ]
        )

    lines.extend(
        [
            "| Machine | Mean Dimension | Cp | Cpk | Yield Rate | Defect Count |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for row in machine_rows:
        lines.append(
            f"| {row['machine_id']} | {row['mean_dimension']:.4f} | {row['cp']:.2f} | {row['cpk']:.2f} | {row['yield_rate'] * 100:.2f}% | {row['defect_count']} |"
        )

    lines.extend(
        [
            "",
            "## Operator-Level Defect Rate",
            "",
            "| Operator | Records | Defect Count | Defect Rate | Yield Rate |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for row in operator_rows:
        lines.append(
            f"| {row['operator']} | {row['record_count']} | {row['defect_count']} | {row['defect_rate'] * 100:.2f}% | {row['yield_rate'] * 100:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## Visual Analysis",
            "",
            "![Control chart](figures/control_chart.svg)",
            "",
            "![Cpk analysis](figures/cpk_analysis.svg)",
            "",
            "![Yield trend](figures/yield_trend.svg)",
            "",
            "![Defect Pareto](figures/defect_pareto.svg)",
            "",
            "![Cpk by machine](figures/machine_cpk.svg)",
            "",
            "![Yield by machine](figures/machine_yield.svg)",
            "",
            "![Defects by machine](figures/machine_defects.svg)",
            "",
            "## Method Notes",
            "",
            "For simplicity, this project estimates X-bar control limits using the empirical standard deviation of daily subgroup means. A future improvement is to implement classical X-bar/R control limits using A2, D3 and D4 constants.",
            "",
            "## Recommendations",
            "",
            "1. Investigate late-period mean-shift signals by machine and operator to determine whether process drift is related to equipment wear or setup changes.",
            "2. Prioritize the largest Pareto defect categories before expanding improvement work to lower-frequency defects.",
            "3. Re-center the process mean closer to the target dimension before increasing throughput, because Cpk is more sensitive to centering than Cp.",
            "4. Continue monitoring daily X-bar behavior and yield trend to confirm whether corrective actions improve stability.",
            "",
        ]
    )

    output_path.write_text(render_markdown(lines), encoding="utf-8")


def save_metrics(metrics: dict, output_path) -> None:
    output_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
