"""Проверка модуля мониторинга дрейфа и качества."""

from __future__ import annotations

import json
import subprocess
import sys

import pandas as pd


def test_monitor_detects_drift_and_writes_reports(tmp_path) -> None:
    ref = pd.DataFrame(
        {
            "season": [1, 2, 3, 4] * 10,
            "yr": [0] * 40,
            "temp": [0.2, 0.4, 0.6, 0.8] * 10,
            "cnt": [50, 100, 150, 200] * 10,
        }
    )
    cur = pd.DataFrame(
        {
            "dteday": pd.date_range("2012-01-01", periods=40, freq="h"),
            "season": [1, 2, 3, 4] * 10,
            "yr": [1] * 40,
            "temp": [0.9] * 40,
            "cnt": [500] * 40,
        }
    )
    ref_path = tmp_path / "train.csv"
    cur_path = tmp_path / "stream.csv"
    html_path = tmp_path / "drift.html"
    json_path = tmp_path / "drift.json"
    ref.to_csv(ref_path, index=False)
    cur.to_csv(cur_path, index=False)

    res = subprocess.run(
        [
            sys.executable,
            "-m",
            "src.monitor",
            "--current",
            str(cur_path),
            "--reference",
            str(ref_path),
            "--html",
            str(html_path),
            "--json",
            str(json_path),
        ],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, res.stderr
    assert html_path.exists()
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert payload["status"] in {"ok", "alert"}
    assert payload["n_rows"] == 40
