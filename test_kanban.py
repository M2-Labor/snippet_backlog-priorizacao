"""Testes offline das métricas Kanban."""

from __future__ import annotations

from kanban import metricas_kanban

ITENS = [
    {"criado_em": 0, "iniciado_em": 1, "concluido_em": 5},
    {"criado_em": 0, "iniciado_em": 2, "concluido_em": 9},
    {"criado_em": 0, "iniciado_em": 3, "concluido_em": None},
    {"criado_em": 0, "iniciado_em": None, "concluido_em": None},
]


def test_lead_time_medio() -> None:
    """Lead time médio dos concluídos: (5 + 9) / 2 = 7."""
    assert metricas_kanban(ITENS)["lead_time_medio"] == 7.0


def test_cycle_time_medio() -> None:
    """Cycle time médio: (4 + 7) / 2 = 5.5."""
    assert metricas_kanban(ITENS)["cycle_time_medio"] == 5.5


def test_throughput() -> None:
    """Dois itens concluídos no período."""
    assert metricas_kanban(ITENS)["throughput"] == 2


def test_wip() -> None:
    """Um item iniciado e não concluído está em WIP."""
    assert metricas_kanban(ITENS)["wip"] == 1


def test_sem_itens() -> None:
    """Conjunto vazio zera as métricas."""
    assert metricas_kanban([]) == {
        "lead_time_medio": 0.0,
        "cycle_time_medio": 0.0,
        "throughput": 0,
        "wip": 0,
    }


def test_concluido_sem_iniciado_nao_conta_cycle_time() -> None:
    """Item concluído sem ``iniciado_em`` entra só no lead time."""
    itens = [{"criado_em": 0, "iniciado_em": None, "concluido_em": 4}]
    metricas = metricas_kanban(itens)
    assert metricas["lead_time_medio"] == 4.0
    assert metricas["cycle_time_medio"] == 0.0
    assert metricas["throughput"] == 1
