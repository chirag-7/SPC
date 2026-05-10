from __future__ import annotations

import json


def build_quality_report(metrics: dict, output_path) -> None:
    capability = metrics["capability"]
    signals = metrics["spc_signals"]
    top_defects = metrics["top_defects"]

    lines = [
        "# Manufacturing Quality Report",
        "",
        "## Executive Summary",
        "",
        f"The simulated process produced {metrics['record_count']:,} observations across {metrics['date_count']} production days. "
        f"The process mean was {capability['mean']:.4f} with an estimated sigma of {capability['sigma']:.4f}. "
        f"Cp was {capability['cp']:.2f} and Cpk was {capability['cpk']:.2f}, indicating a process that is close to capable but still affected by centering and drift risk.",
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
            "## Recommendations",
            "",
            "1. Investigate late-period mean-shift signals by machine and operator to determine whether process drift is related to equipment wear or setup changes.",
            "2. Prioritize the largest Pareto defect categories before expanding improvement work to lower-frequency defects.",
            "3. Re-center the process mean closer to the target dimension before increasing throughput, because Cpk is more sensitive to centering than Cp.",
            "4. Continue monitoring daily X-bar behavior and yield trend to confirm whether corrective actions improve stability.",
            "",
        ]
    )

    output_path.write_text("\n".join(lines), encoding="utf-8")


def save_metrics(metrics: dict, output_path) -> None:
    output_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
