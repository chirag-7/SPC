from __future__ import annotations

import numpy as np
import pandas as pd

from src.config import N_RECORDS, RANDOM_SEED, TARGET_DIMENSION


def generate_manufacturing_data(n_records: int = N_RECORDS, seed: int = RANDOM_SEED) -> pd.DataFrame:
    """Generate realistic manufacturing quality data with mild drift and machine effects."""
    rng = np.random.default_rng(seed)

    dates = pd.date_range("2025-01-01", periods=100, freq="D")
    machines = np.array(["M1", "M2", "M3", "M4"])
    operators = np.array(["Ava", "Ben", "Chen", "Diaz", "Emma"])
    defect_types = np.array(["None", "Scratch", "Dimension", "Surface", "Contamination", "Assembly"])
    defect_probs = np.array([0.865, 0.045, 0.035, 0.025, 0.018, 0.012])

    date = rng.choice(dates, n_records)
    machine_id = rng.choice(machines, n_records, p=[0.26, 0.24, 0.25, 0.25])
    operator = rng.choice(operators, n_records)

    day_index = (pd.Series(date) - dates.min()).dt.days.to_numpy()
    machine_effect = pd.Series(machine_id).map({"M1": 0.00, "M2": 0.03, "M3": -0.02, "M4": 0.06}).to_numpy()
    process_drift = np.where(day_index > 65, (day_index - 65) * 0.0018, 0.0)

    temperature = rng.normal(72.0, 2.4, n_records) + machine_effect * 8
    pressure = rng.normal(30.0, 1.1, n_records) + machine_effect * 4
    dimension_noise = rng.normal(0, 0.145, n_records)
    dimension = TARGET_DIMENSION + machine_effect + process_drift + 0.006 * (temperature - 72) + dimension_noise

    defect_type = rng.choice(defect_types, n_records, p=defect_probs)
    defect_penalty = np.where(defect_type == "None", 0.0, rng.uniform(0.018, 0.09, n_records))
    yield_rate = 0.982 - np.abs(dimension - TARGET_DIMENSION) * 0.045 - defect_penalty + rng.normal(0, 0.006, n_records)
    yield_rate = np.clip(yield_rate, 0.86, 0.995)

    df = pd.DataFrame(
        {
            "date": pd.to_datetime(date).date,
            "batch_id": [f"B{1000 + i:04d}" for i in range(n_records)],
            "machine_id": machine_id,
            "operator": operator,
            "temperature": np.round(temperature, 2),
            "pressure": np.round(pressure, 2),
            "dimension": np.round(dimension, 4),
            "defect_type": defect_type,
            "yield_rate": np.round(yield_rate, 4),
        }
    )

    return df.sort_values(["date", "batch_id"]).reset_index(drop=True)
