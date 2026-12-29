"""Métricas de fluxo Kanban: lead time, cycle time, throughput e WIP.

Absorve a proposta 24 (métrica Kanban) no snippet de backlog, sem novo repo.
Trabalha com itens individuais (``criado_em``, ``iniciado_em``, ``concluido_em``
em unidades arbitrárias, ex.: dias). Stdlib only.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any


def _media(valores: list[float]) -> float:
    """Média aritmética arredondada; zero quando vazio."""
    if not valores:
        return 0.0
    return round(sum(valores) / len(valores), 2)


def metricas_kanban(itens: Iterable[dict[str, Any]]) -> dict[str, float | int]:
    """Calcula métricas de fluxo a partir dos itens.

    Args:
        itens: Itens com ``criado_em``, ``iniciado_em`` e ``concluido_em``
            (``None`` quando a etapa não ocorreu).

    Returns:
        Dicionário com ``lead_time_medio``, ``cycle_time_medio``,
        ``throughput`` e ``wip``.
    """
    lista = list(itens)
    concluidos = [i for i in lista if i.get("concluido_em") is not None]
    lead_times: list[float] = []
    cycle_times: list[float] = []

    for item in concluidos:
        fim = float(item["concluido_em"])
        inicio_criacao = float(item["criado_em"])
        lead_times.append(fim - inicio_criacao)
        iniciado = item.get("iniciado_em")
        if iniciado is not None:
            cycle_times.append(fim - float(iniciado))

    wip = sum(
        1
        for i in lista
        if i.get("iniciado_em") is not None and i.get("concluido_em") is None
    )
    return {
        "lead_time_medio": _media(lead_times),
        "cycle_time_medio": _media(cycle_times),
        "throughput": len(concluidos),
        "wip": wip,
    }
