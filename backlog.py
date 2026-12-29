"""Priorização de backlog com RICE e indicadores de entrega.

Demonstra gestão de demandas de IP&D: cada item tem alcance, impacto,
confiança e esforço; a pontuação RICE ordena o backlog. Também calcula KPIs
simples de entrega (por status e esforço total). Stdlib only.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

STATUS_VALIDOS = ("backlog", "em_andamento", "concluido")

# Item de backlog: nome, alcance, impacto, confianca, esforco e status opcional.
Item = dict[str, Any]


def validar_item(item: Item) -> None:
    """Valida os campos de um item de backlog.

    Args:
        item: Item a validar.

    Raises:
        ValueError: Se algum campo obrigatório estiver ausente ou fora da faixa.
    """
    for campo in ("nome", "alcance", "impacto", "confianca", "esforco"):
        if campo not in item:
            raise ValueError(f"campo obrigatório ausente: {campo}")
    if item.get("esforco", 0) <= 0:
        raise ValueError("esforco deve ser > 0")
    if item.get("status", "backlog") not in STATUS_VALIDOS:
        raise ValueError(f"status inválido: {item.get('status')!r}")


def score_rice(item: Item) -> float:
    """Calcula o RICE: (alcance × impacto × confiança) / esforço.

    Args:
        item: Item com alcance, impacto, confiança e esforço.

    Returns:
        Pontuação RICE arredondada em 2 casas.

    Raises:
        ValueError: Se o item for inválido.
    """
    validar_item(item)
    valor = (
        float(item["alcance"])
        * float(item["impacto"])
        * float(item["confianca"])
        / float(item["esforco"])
    )
    return round(valor, 2)


def priorizar(itens: Iterable[Item]) -> list[dict[str, object]]:
    """Ordena os itens por RICE decrescente.

    Args:
        itens: Itens do backlog.

    Returns:
        Lista de dicionários com ``nome``, ``score`` e ``status``.
    """
    pontuados = [
        {
            "nome": item["nome"],
            "score": score_rice(item),
            "status": item.get("status", "backlog"),
        }
        for item in itens
    ]
    pontuados.sort(key=lambda x: (-float(x["score"]), str(x["nome"])))
    return pontuados


def filtrar_status(itens: Iterable[Item], status: str) -> list[Item]:
    """Filtra itens por status.

    Args:
        itens: Itens do backlog.
        status: Um de ``STATUS_VALIDOS``.

    Returns:
        Itens com o status solicitado.

    Raises:
        ValueError: Se o status for inválido.
    """
    if status not in STATUS_VALIDOS:
        raise ValueError(f"status inválido: {status!r}")
    return [item for item in itens if item.get("status", "backlog") == status]


def resumo_kpis(itens: Iterable[Item]) -> dict[str, object]:
    """Resume o backlog por status e esforço.

    Args:
        itens: Itens do backlog.

    Returns:
        Dicionário com contagem por status e esforço total (todos / concluídos).
    """
    lista = list(itens)
    contagem = {status: len(filtrar_status(lista, status)) for status in STATUS_VALIDOS}
    esforco_total = round(sum(float(i.get("esforco", 0)) for i in lista), 2)
    esforco_concluido = round(
        sum(float(i.get("esforco", 0)) for i in filtrar_status(lista, "concluido")), 2
    )
    return {
        "total": len(lista),
        "por_status": contagem,
        "esforco_total": esforco_total,
        "esforco_concluido": esforco_concluido,
    }
