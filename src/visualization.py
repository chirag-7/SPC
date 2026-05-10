from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt


def save_control_chart(control_df: pd.DataFrame, output_path) -> None:
    fig, ax = plt.subplots(figsize=(11, 5.5))
    x = pd.to_datetime(control_df["date"])
    ax.plot(x, control_df["sample_mean"], color="#2563eb", linewidth=1.8, marker="o", markersize=3, label="Daily mean")
    ax.plot(x, control_df["center_line"], color="#111827", linewidth=1.2, label="Center line")
    ax.plot(x, control_df["ucl"], color="#dc2626", linestyle="--", linewidth=1.2, label="UCL")
    ax.plot(x, control_df["lcl"], color="#dc2626", linestyle="--", linewidth=1.2, label="LCL")
    signals = control_df[control_df["out_of_control"] | control_df["trend_signal"] | control_df["mean_shift_signal"]]
    ax.scatter(pd.to_datetime(signals["date"]), signals["sample_mean"], color="#f97316", s=36, zorder=4, label="SPC signal")
    ax.set_title("X-bar Control Chart")
    ax.set_xlabel("Date")
    ax.set_ylabel("Dimension")
    ax.grid(alpha=0.25)
    ax.legend(loc="best")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_cpk_chart(df: pd.DataFrame, metrics: dict[str, float], output_path) -> None:
    values = df["dimension"]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.hist(values, bins=36, density=True, color="#93c5fd", edgecolor="#1f2937", alpha=0.82)

    x = np.linspace(values.min(), values.max(), 400)
    sigma = metrics["sigma"]
    mean = metrics["mean"]
    normal_pdf = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / sigma) ** 2)
    ax.plot(x, normal_pdf, color="#111827", linewidth=2, label="Normal fit")
    ax.axvline(metrics["lsl"], color="#dc2626", linestyle="--", label="LSL")
    ax.axvline(metrics["usl"], color="#dc2626", linestyle="--", label="USL")
    ax.axvline(mean, color="#16a34a", linewidth=1.6, label="Mean")
    ax.set_title(f"Process Capability Analysis | Cp={metrics['cp']:.2f}, Cpk={metrics['cpk']:.2f}")
    ax.set_xlabel("Dimension")
    ax.set_ylabel("Density")
    ax.grid(alpha=0.2)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_yield_trend(yield_df: pd.DataFrame, output_path) -> None:
    fig, ax = plt.subplots(figsize=(11, 5))
    x = pd.to_datetime(yield_df["date"])
    ax.plot(x, yield_df["yield_rate"] * 100, color="#0f766e", linewidth=2)
    ax.axhline(97.0, color="#dc2626", linestyle="--", linewidth=1.2, label="97% target")
    ax.set_title("Yield Rate Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Yield rate (%)")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_defect_pareto(pareto_df: pd.DataFrame, output_path) -> None:
    fig, ax1 = plt.subplots(figsize=(9.5, 5.3))
    ax2 = ax1.twinx()
    ax1.bar(pareto_df["defect_type"], pareto_df["count"], color="#f59e0b", edgecolor="#111827")
    ax2.plot(pareto_df["defect_type"], pareto_df["cum_pct"], color="#2563eb", marker="o", linewidth=2)
    ax2.axhline(80, color="#dc2626", linestyle="--", linewidth=1.1)
    ax1.set_title("Defect Pareto Chart")
    ax1.set_xlabel("Defect type")
    ax1.set_ylabel("Defect count")
    ax2.set_ylabel("Cumulative percent")
    ax2.set_ylim(0, 105)
    ax1.grid(axis="y", alpha=0.22)
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_machine_cpk_chart(machine_df: pd.DataFrame, output_path) -> None:
    fig, ax = plt.subplots(figsize=(8.5, 5))
    colors = ["#16a34a" if value >= 1.33 else "#f59e0b" if value >= 1.0 else "#dc2626" for value in machine_df["cpk"]]
    ax.bar(machine_df["machine_id"], machine_df["cpk"], color=colors, edgecolor="#111827")
    ax.axhline(1.33, color="#16a34a", linestyle="--", linewidth=1.2, label="Preferred Cpk target")
    ax.axhline(1.00, color="#dc2626", linestyle="--", linewidth=1.2, label="Minimum capability")
    ax.set_title("Cpk by Machine")
    ax.set_xlabel("Machine")
    ax.set_ylabel("Cpk")
    ax.set_ylim(0, max(1.5, machine_df["cpk"].max() + 0.2))
    ax.grid(axis="y", alpha=0.22)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_machine_yield_chart(machine_df: pd.DataFrame, output_path) -> None:
    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.bar(machine_df["machine_id"], machine_df["yield_rate"] * 100, color="#0f766e", edgecolor="#111827")
    ax.axhline(97.0, color="#dc2626", linestyle="--", linewidth=1.2, label="97% target")
    ax.set_title("Yield Rate by Machine")
    ax.set_xlabel("Machine")
    ax.set_ylabel("Yield rate (%)")
    ax.set_ylim(90, 100)
    ax.grid(axis="y", alpha=0.22)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_machine_defects_chart(machine_df: pd.DataFrame, output_path) -> None:
    sorted_df = machine_df.sort_values("defect_count", ascending=False)
    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.bar(sorted_df["machine_id"], sorted_df["defect_count"], color="#7c3aed", edgecolor="#111827")
    ax.set_title("Defect Count by Machine")
    ax.set_xlabel("Machine")
    ax.set_ylabel("Defect count")
    ax.grid(axis="y", alpha=0.22)
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_machine_defect_chart(machine_df: pd.DataFrame, output_path) -> None:
    save_machine_defects_chart(machine_df, output_path)
