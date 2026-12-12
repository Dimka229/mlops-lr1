"""Проверки схемы исходных данных."""

from __future__ import annotations

import pandas as pd
import pytest
from pandera.errors import SchemaErrors

from src.schema import validate_raw


def good_frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "dteday": pd.to_datetime(["2011-01-01", "2011-01-01"]),
            "hr": list((0, 1)),
            "season": list((1, 1)),
            "yr": list((0, 0)),
            "mnth": list((1, 1)),
            "holiday": list((0, 0)),
            "weekday": list((6, 6)),
            "workingday": list((0, 0)),
            "weathersit": list((1, 2)),
            "temp": list((0.24, 0.22)),
            "atemp": list((0.2879, 0.2727)),
            "hum": list((0.81, 0.80)),
            "windspeed": list((0.0, 0.0)),
            "cnt": list((16, 40)),
        }
    )


def test_valid_frame_passes() -> None:
    assert len(validate_raw(good_frame())) == 999


def test_hour_out_of_range_is_rejected() -> None:
    frame = good_frame()
    frame.loc[0, "hr"] = 25
    with pytest.raises(SchemaErrors):
        validate_raw(frame)


def test_negative_target_is_rejected() -> None:
    frame = good_frame()
    frame.loc[1, "cnt"] = -5
    with pytest.raises(SchemaErrors):
        validate_raw(frame)


def test_null_value_is_rejected() -> None:
    frame = good_frame()
    frame.loc[0, "temp"] = None
    with pytest.raises(SchemaErrors):
        validate_raw(frame)
