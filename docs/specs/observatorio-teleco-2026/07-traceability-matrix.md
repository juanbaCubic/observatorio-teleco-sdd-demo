# Matriz de trazabilidad

| Requirement | Acceptance Criteria | Task | Artefacto | Evidencia | Estado |
|---|---|---|---|---|---|
| SP-JOBS-001 · Dataset de ofertas | AC-03 · Salario bruto anual EUR | T-JOBS-004 | `scripts/normalize/salary.py` | `pytest scripts/normalize/test_salary.py` | Validated |
| SP-JOBS-001 · Dataset de ofertas | AC-01 · Campos obligatorios | T-JOBS-001 | Plantilla Excel | Pendiente | Ready |
| SP-JOBS-001 · Dataset de ofertas | AC-06 · Duplicados | T-JOBS-005 | `duplicate_detector.py` | Pendiente | Ready |
| SP-ANALYSIS-001 · Informe | AC-01 · ≥ 5 indicadores | T-AN-003 | Dashboard Power BI / notebook | Pendiente | In progress |
| SP-PG-001 · Catálogo postgrados | AC-02 · Oficial vs propio | T-PG-002 | Catálogo postgrados.xlsx | Pendiente | Ready |

## Lectura docente

La matriz permite responder rapidamente:

- Que requisito justifica cada trabajo.
- Que criterio de aceptacion se cubre.
- Que task lo ejecuta.
- Que artefacto se modifica.
- Que evidencia valida el resultado.
- En que estado se encuentra.
