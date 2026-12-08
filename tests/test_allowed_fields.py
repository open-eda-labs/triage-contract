"""docs/allowed-fields.md cobre exatamente os campos de data do alerta."""

import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = "| Campo | Classe | Vai ao modelo | Motivo |"


def rows():
    lines = (ROOT / "docs" / "allowed-fields.md").read_text(encoding="utf-8").splitlines()
    start = lines.index(HEADER) + 2
    table = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip("|").split("|")]
        table.append((cells[0].strip("`"), cells[1], cells[2]))
    return table


def test_table_matches_schema():
    schema = yaml.safe_load((ROOT / "schemas" / "alert-event.yaml").read_text(encoding="utf-8"))
    expected = set(schema["$defs"]["alertData"]["properties"])
    found = {name for name, _, _ in rows()}
    assert found == expected, f"sobram {sorted(found - expected)}, faltam {sorted(expected - found)}"


def test_rule_name_not_sent():
    sent = {name: sent for name, _, sent in rows()}
    assert sent["rule_name"] == "não"


def test_classes_valid():
    assert all(c in {"D0", "D1", "D2", "D3"} for _, c, _ in rows())
