import pandas as pd

from src.spc import capability_metrics, detect_mean_shift, detect_sustained_trends, machine_level_summary


def test_capability_metrics_uses_cp_cpk_formulas():
    values = pd.Series([49.8, 49.9, 50.0, 50.1, 50.2])
    metrics = capability_metrics(values, lsl=49.5, usl=50.5)

    sigma = values.std(ddof=1)
    expected_cp = (50.5 - 49.5) / (6 * sigma)
    expected_cpk = min((50.5 - values.mean()) / (3 * sigma), (values.mean() - 49.5) / (3 * sigma))

    assert round(metrics["cp"], 6) == round(expected_cp, 6)
    assert round(metrics["cpk"], 6) == round(expected_cpk, 6)


def test_sustained_trend_detection_flags_increasing_run():
    values = pd.Series([1, 2, 3, 4, 5, 6, 7, 8])
    signals = detect_sustained_trends(values, run_length=7)

    assert signals.iloc[-1]


def test_mean_shift_detection_flags_run_above_center():
    values = pd.Series([10, 11, 11, 11, 11, 11, 11, 11, 11])
    signals = detect_mean_shift(values, center_line=10, run_length=8)

    assert signals.iloc[-1]


def test_machine_summary_returns_capability_and_quality_metrics():
    df = pd.DataFrame(
        {
            "machine_id": ["M1", "M1", "M2", "M2"],
            "dimension": [49.9, 50.1, 49.8, 50.2],
            "yield_rate": [0.98, 0.97, 0.96, 0.95],
            "defect_type": ["None", "Scratch", "None", "Surface"],
        }
    )

    summary = machine_level_summary(df, lsl=49.5, usl=50.5)

    assert set(summary["machine_id"]) == {"M1", "M2"}
    assert set(summary["defect_count"]) == {1}
    assert {"cp", "cpk", "yield_rate"}.issubset(summary.columns)
