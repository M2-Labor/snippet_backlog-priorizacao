"""Demo offline da priorização de backlog.

Uso::

    python run.py
"""

from __future__ import annotations

from backlog import Item, priorizar, resumo_kpis
from kanban import metricas_kanban

ITENS: list[Item] = [
    {
        "nome": "automatizar triagem de chamados",
        "status": "backlog",
        "alcance": 500,
        "impacto": 3,
        "confianca": 0.8,
        "esforco": 5,
    },
    {
        "nome": "dashboard de produtividade",
        "status": "em_andamento",
        "alcance": 120,
        "impacto": 2,
        "confianca": 0.9,
        "esforco": 3,
    },
    {
        "nome": "integração ERP",
        "status": "concluido",
        "alcance": 800,
        "impacto": 3,
        "confianca": 0.7,
        "esforco": 13,
    },
]


def main() -> int:
    """Executa a demo e imprime o ranking e os KPIs.

    Returns:
        ``0`` em sucesso.
    """
    print("ranking RICE:")
    for posicao, item in enumerate(priorizar(ITENS), start=1):
        print(f"  {posicao}. {item['nome']} -> {item['score']} ({item['status']})")
    print("kpis:", resumo_kpis(ITENS))
    print(
        "kanban:",
        metricas_kanban(
            [
                {"criado_em": 0, "iniciado_em": 1, "concluido_em": 5},
                {"criado_em": 0, "iniciado_em": 3, "concluido_em": None},
            ]
        ),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
