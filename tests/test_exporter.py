"""Tests for the exporter module."""

from __future__ import annotations

import io
import json

import pytest

from exporter import export, to_csv, to_json, to_markdown

COLUMNS = ["id", "name", "qty"]
ROWS = [[1, "a", 10], [2, "b", 20]]


def test_csv_round_trip() -> None:
    blob = to_csv(COLUMNS, ROWS).decode("utf-8")
    lines = blob.strip().splitlines()
    assert lines[0] == "id,name,qty"
    assert "a" in lines[1] and "10" in lines[1]


def test_json_export_is_list_of_dicts() -> None:
    blob = to_json(COLUMNS, ROWS).decode("utf-8")
    data = json.loads(blob)
    assert isinstance(data, list)
    assert data[0]["name"] == "a"


def test_markdown_export_has_separator_row() -> None:
    blob = to_markdown(COLUMNS, ROWS).decode("utf-8")
    compact = blob.replace(" ", "")
    assert "|---|---|---|" in compact
    assert "| a |" in blob


def test_excel_export_returns_bytes() -> None:
    pytest.importorskip("openpyxl")
    blob = export("excel", COLUMNS, ROWS)
    # XLSX is a zip — magic bytes are PK\x03\x04
    assert blob[:2] == b"PK"


def test_unknown_format_raises() -> None:
    with pytest.raises(ValueError):
        export("foo", COLUMNS, ROWS)


def test_excel_preserves_literal_text_and_numeric_types() -> None:
    openpyxl = pytest.importorskip("openpyxl")
    blob = export("excel", ["=heading", "number"], [["=2+2", -1], ["#N/A", 4]])
    workbook = openpyxl.load_workbook(io.BytesIO(blob))
    sheet = workbook.active

    assert (sheet["A1"].value, sheet["A1"].data_type) == ("=heading", "s")
    assert (sheet["A2"].value, sheet["A2"].data_type) == ("=2+2", "s")
    assert (sheet["A3"].value, sheet["A3"].data_type) == ("#N/A", "s")
    assert (sheet["B2"].value, sheet["B2"].data_type) == (-1, "n")
