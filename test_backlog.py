"""Testes offline da priorização de backlog."""

from __future__ import annotations

import pytest

from backlog import Item, filtrar_status, priorizar, resumo_kpis, score_rice, validar_item

ITEM: Item = {
    "nome": "automatizar triagem",
    "status": "backlog",
    "alcance": 500,
    "impacto": 3,
    "confianca": 0.8,
    "esforco": 5,
}


def test_score_rice() -> None:
    """RICE = (500 × 3 × 0,8) / 5 = 240."""
    assert score_rice(ITEM) == 240.0


def test_item_sem_campo_obrigatorio() -> None:
    """Campo ausente levanta ValueError."""
    with pytest.raises(ValueError, match="campo obrigatório"):
        score_rice({"nome": "x"})


def test_esforco_zero_invalido() -> None:
    """Esforço não positivo levanta ValueError."""
    with pytest.raises(ValueError, match="esforco"):
        score_rice({**ITEM, "esforco": 0})


def test_status_invalido() -> None:
    """Status desconhecido levanta ValueError."""
    with pytest.raises(ValueError, match="status"):
        validar_item({**ITEM, "status": "cancelado"})


def test_priorizar_ordena_por_score() -> None:
    """Item de maior RICE vem primeiro."""
    itens = [
        {**ITEM, "nome": "menor", "alcance": 10},
        {**ITEM, "nome": "maior", "alcance": 1000},
    ]
    resultado = priorizar(itens)
    assert [r["nome"] for r in resultado] == ["maior", "menor"]


def test_priorizar_usa_backlog_como_status_padrao() -> None:
    """Item sem status conta como backlog."""
    sem_status: Item = {k: v for k, v in ITEM.items() if k != "status"}  # type: ignore[typeddict-item]
    resultado = priorizar([sem_status])
    assert resultado[0]["status"] == "backlog"


def test_filtrar_status() -> None:
    """Filtro devolve apenas itens do status pedido."""
    itens = [ITEM, {**ITEM, "nome": "feito", "status": "concluido"}]
    assert [i["nome"] for i in filtrar_status(itens, "concluido")] == ["feito"]


def test_filtrar_status_invalido() -> None:
    """Filtrar por status inválido levanta ValueError."""
    with pytest.raises(ValueError, match="status"):
        filtrar_status([ITEM], "x")


def test_resumo_kpis() -> None:
    """KPIs contam itens por status e esforço."""
    itens = [
        ITEM,
        {**ITEM, "nome": "em andamento", "status": "em_andamento", "esforco": 2},
        {**ITEM, "nome": "feito", "status": "concluido", "esforco": 3},
    ]
    kpis = resumo_kpis(itens)
    assert kpis["total"] == 3
    assert kpis["por_status"] == {"backlog": 1, "em_andamento": 1, "concluido": 1}
    assert kpis["esforco_total"] == 10.0
    assert kpis["esforco_concluido"] == 3.0
