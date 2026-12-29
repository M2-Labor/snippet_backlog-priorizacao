# backlog-priorizacao

![Banner](assets/banner.svg)

[![CI](https://github.com/M2-Labor/snippet_backlog-priorizacao/actions/workflows/ci.yml/badge.svg)](https://github.com/M2-Labor/snippet_backlog-priorizacao/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Tests](https://img.shields.io/badge/tests-15%20passed-brightgreen)

Priorização de backlog com **RICE** e KPIs de entrega por status e esforço.
Ferramenta executável para gestão de demandas de IP&D. Stdlib only.

## Em 30 segundos

- **Problema:** priorizar backlog por opinião não sustenta decisão nem discurso com diretoria.
- **Decisão:** pontuar cada item por RICE (alcance × impacto × confiança ÷ esforço) com validação de faixas, ranking determinístico e KPIs por status.
- **Prova:** ranking + resumo de KPIs na demo; 9 testes offline.
- **Limitação:** entrada manual em lista; não integra Jira/Trello nem calcula WSJF.

## Como rodar

```bash
python run.py
```

Testes:

```bash
python -m pytest -q --cov=backlog --cov-report=term
```

## O que prova

- Cálculo **RICE** válido com validação de campos e faixas
- Ranking determinístico do backlog por score
- Filtro por status (`backlog`, `em_andamento`, `concluido`)
- KPIs de entrega: total, contagem por status, esforço total e concluído
- 9 testes offline

## Output real

```text
$ python run.py
ranking RICE:
  1. automatizar triagem de chamados -> 240.0 (backlog)
  2. integração ERP -> 129.23 (concluido)
  3. dashboard de produtividade -> 72.0 (em_andamento)
kpis: {'total': 3, 'por_status': {'backlog': 1, 'em_andamento': 1, 'concluido': 1}, 'esforco_total': 21.0, 'esforco_concluido': 13.0}
```

## Métricas Kanban (proposta 24 absorvida)

`kanban.py` calcula `lead_time_medio`, `cycle_time_medio`, `throughput` e `wip`
a partir de itens com `criado_em`/`iniciado_em`/`concluido_em` — 6 testes
offline em `test_kanban.py`.

## Limitação

Não lê Jira/Trello/GitHub Issues; entrada é uma lista de dicionários. Próximo
passo: importar/exportar CSV e adicionar WSJF como alternativa ao RICE.

## Estrutura

```text
backlog.py     # RICE, filtro e KPIs
run.py         # demo offline
test_backlog.py
```
