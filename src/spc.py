from __future__ import annotations

import pandas as pd


def capability_metrics(values: pd.Series, lsl: float, usl: float) -> dict[str, float]:
    mean = float(values.mean())
    sigma = float(values.std(ddof=1))
    cp = (usl - lsl) / (6 * sigma)
    cpk = min((usl - mean) / (3 * sigma), (mean - lsl) / (3 * sigma))
    return {"mean": mean, "sigma": sigma, "cp": float(cp), "cpk": float(cpk), "lsl": lsl, "usl": usl}


def xbar_control_chart(df: pd.DataFrame, value_col: str = "dimension", group_col: str = "date") -> pd.DataFrame:
    daily = (
        df.groupby(group_col)
        .agg(sample_mean=(value_col, "mean"), sample_range=(value_col, lambda x: x.max() - x.min()), n=(value_col, "size"))
        .reset_index()
        .sort_values(group_col)
    )
    center = daily["sample_mean"].mean()
    sigma_xbar = daily["sample_mean"].std(ddof=1)
    daily["center_line"] = center
    daily["ucl"] = center + 3 * sigma_xbar
    daily["lcl"] = center - 3 * sigma_xbar
    daily["out_of_control"] = (daily["sample_mean"] > daily["ucl"]) | (daily["sample_mean"] < daily["lcl"])
    daily["trend_signal"] = detect_sustained_trends(daily["sample_mean"])
    daily["mean_shift_signal"] = detect_mean_shift(daily["sample_mean"], center)
    return daily


def detect_sustained_trends(values: pd.Series, run_length: int = 7) -> pd.Series:
    diffs = values.diff()
    increasing = diffs.gt(0)
    decreasing = diffs.lt(0)
    signal = pd.Series(False, index=values.index)

    for i in range(run_length, len(values)):
        inc_run = increasing.iloc[i - run_length + 1 : i + 1].all()
        dec_run = decreasing.iloc[i - run_length + 1 : i + 1].all()
        if inc_run or dec_run:
            signal.iloc[i] = True

    return signal


def detect_mean_shift(values: pd.Series, center_line: float, run_length: int = 8) -> pd.Series:
    above = values.gt(center_line)
    below = values.lt(center_line)
    signal = pd.Series(False, index=values.index)

    for i in range(run_length - 1, len(values)):
        if above.iloc[i - run_length + 1 : i + 1].all() or below.iloc[i - run_length + 1 : i + 1].all():
            signal.iloc[i] = True

    return signal


def defect_pareto(df: pd.DataFrame) -> pd.DataFrame:
    defects = df[df["defect_type"] != "None"]["defect_type"].value_counts().rename_axis("defect_type").reset_index(name="count")
    defects["cum_pct"] = defects["count"].cumsum() / defects["count"].sum() * 100
    return defects


def yield_trend(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("date", as_index=False).agg(yield_rate=("yield_rate", "mean")).sort_values("date")


def machine_level_summary(df: pd.DataFrame, lsl: float, usl: float) -> pd.DataFrame:
    rows = []
    for machine_id, group in df.groupby("machine_id"):
        metrics = capability_metrics(group["dimension"], lsl, usl)
        rows.append(
            {
                "machine_id": machine_id,
                "mean_dimension": metrics["mean"],
                "sigma": metrics["sigma"],
                "cp": metrics["cp"],
                "cpk": metrics["cpk"],
                "yield_rate": group["yield_rate"].mean(),
                "defect_count": int((group["defect_type"] != "None").sum()),
                "record_count": int(len(group)),
            }
        )
    return pd.DataFrame(rows).sort_values("machine_id").reset_index(drop=True)


def machine_summary(df: pd.DataFrame, lsl: float, usl: float) -> pd.DataFrame:
    return machine_level_summary(df, lsl, usl)


def operator_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df.assign(is_defect=df["defect_type"] != "None")
        .groupby("operator")
        .agg(record_count=("batch_id", "size"), defect_count=("is_defect", "sum"), yield_rate=("yield_rate", "mean"))
        .reset_index()
    )
    summary["defect_rate"] = summary["defect_count"] / summary["record_count"]
    return summary.sort_values("defect_rate", ascending=False).reset_index(drop=True)


def summarize_signals(control_df: pd.DataFrame) -> dict[str, int]:
    return {
        "out_of_control_points": int(control_df["out_of_control"].sum()),
        "trend_signals": int(control_df["trend_signal"].sum()),
        "mean_shift_signals": int(control_df["mean_shift_signal"].sum()),
    }
