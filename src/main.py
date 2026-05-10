from __future__ import annotations

from src.config import DATA_DIR, DATA_PATH, FIGURES_DIR, LSL, METRICS_PATH, REPORT_PATH, REPORTS_DIR, USL
from src.data_simulation import generate_manufacturing_data
from src.report import build_quality_report, save_metrics
from src.spc import capability_metrics, defect_pareto, machine_level_summary, operator_summary, summarize_signals, xbar_control_chart, yield_trend
from src.visualization import (
    save_control_chart,
    save_cpk_chart,
    save_defect_pareto,
    save_machine_cpk_chart,
    save_machine_defects_chart,
    save_machine_yield_chart,
    save_yield_trend,
)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    df = generate_manufacturing_data()
    df.to_csv(DATA_PATH, index=False)

    capability = capability_metrics(df["dimension"], LSL, USL)
    control_df = xbar_control_chart(df)
    pareto_df = defect_pareto(df)
    yield_df = yield_trend(df)
    machine_df = machine_level_summary(df, LSL, USL)
    operator_df = operator_summary(df)

    save_control_chart(control_df, FIGURES_DIR / "control_chart.svg")
    save_cpk_chart(df, capability, FIGURES_DIR / "cpk_analysis.svg")
    save_yield_trend(yield_df, FIGURES_DIR / "yield_trend.svg")
    save_defect_pareto(pareto_df, FIGURES_DIR / "defect_pareto.svg")
    save_machine_cpk_chart(machine_df, FIGURES_DIR / "machine_cpk.svg")
    save_machine_yield_chart(machine_df, FIGURES_DIR / "machine_yield.svg")
    save_machine_defects_chart(machine_df, FIGURES_DIR / "machine_defects.svg")

    metrics = {
        "record_count": int(len(df)),
        "date_count": int(df["date"].nunique()),
        "capability": capability,
        "spc_signals": summarize_signals(control_df),
        "top_defects": pareto_df.head(5).to_dict(orient="records"),
        "machine_summary": machine_df.to_dict(orient="records"),
        "operator_summary": operator_df.to_dict(orient="records"),
    }
    save_metrics(metrics, METRICS_PATH)
    build_quality_report(metrics, REPORT_PATH)

    print(f"Wrote dataset: {DATA_PATH}")
    print(f"Wrote report: {REPORT_PATH}")


if __name__ == "__main__":
    main()
