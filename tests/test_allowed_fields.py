"""docs/allowed-fields.md cobre exatamente os campos de data de cada evento: alerta e CI."""

import pathlib

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = "| Campo | Classe | Vai ao modelo | Motivo |"


# Uma tabela por bloco de data, na ordem do documento.
TABLES = ("alertData", "ciData")


def rows(index=0):
    lines = (ROOT / "docs" / "allowed-fields.md").read_text(encoding="utf-8").splitlines()
    headers = [i for i, line in enumerate(lines) if line == HEADER]
    assert len(headers) == len(TABLES), headers
    start = headers[index] + 2
    end = headers[index + 1] if index + 1 < len(headers) else len(lines)
    table = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip("|").split("|")]
        table.append((cells[0].strip("`"), cells[1], cells[2]))
    # Linha em branco no meio da tabela cortaria o resto em silêncio.
    tail = [l for l in lines[start + len(table):end] if l.startswith("|")]
    assert not tail, f"linhas de tabela depois de uma quebra: {tail}"
    return table


@pytest.mark.parametrize("index,definition", enumerate(TABLES))
def test_table_matches_schema(index, definition):
    schema = yaml.safe_load((ROOT / "schemas" / "alert-event.yaml").read_text(encoding="utf-8"))
    expected = set(schema["$defs"][definition]["properties"])
    found = {name for name, _, _ in rows(index)}
    assert found == expected, f"sobram {sorted(found - expected)}, faltam {sorted(expected - found)}"


def test_rule_name_not_sent():
    sent = {name: sent for name, _, sent in rows()}
    assert sent["rule_name"] == "não"


@pytest.mark.parametrize("index", range(len(TABLES)))
def test_classes_valid(index):
    assert all(c in {"D0", "D1", "D2", "D3"} for _, c, _ in rows(index))


@pytest.mark.parametrize("index", range(len(TABLES)))
def test_sent_column_is_sim_or_nao(index):
    assert all(s in {"sim", "não"} for _, _, s in rows(index))


def test_only_rule_name_is_withheld():
    withheld = {name for name, _, s in rows() if s == "não"}
    assert withheld == {"rule_name"}, withheld


@pytest.mark.parametrize("index", range(len(TABLES)))
def test_no_duplicate_rows(index):
    names = [name for name, _, _ in rows(index)]
    assert len(names) == len(set(names))
