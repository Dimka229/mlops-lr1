"""Проверка модуля мониторинга дрейфа и качества."""

from __future__ import annotations

import pandas as pd

from src.monitor import drift_report


def test_drift_report_detects_shift(tmp_path) -> None:
    ref = pd.DataFrame(
        {
            "yr": [0] * 40,
            "temp": [0.2, 0.3, 0.4, 0.5] * 10,
            "hum": [0.5, 0.6, 0.7, 0.8] * 10,
        }
    )
    cur = pd.DataFrame(
        {
            "yr": [1] * 40,
            "temp": [0.85, 0.9, 0.95, 1.0] * 10,
            "hum": [0.5, 0.6, 0.7, 0.8] * 10,
        }
    )
    html_path = tmp_path / "drift.html"
    summary = drift_report(ref, cur, html_path)

    assert html_path.exists()
    assert summary["n_features"] == 3
    assert summary["drifted"] >= 2
    assert summary["share"] > 0.3
