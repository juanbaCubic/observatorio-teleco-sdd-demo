# Validation Report · T-JOBS-004

**Feature:** Normalización de salario  
**Branch:** feature/normalize-salary  
**Commit:** pendiente  
**Reviewer:** Docente / Tech Lead  
**Date:** 2026-03-11

## Scope reviewed

Se revisa la implementacion de la normalizacion de salario para la spec `SP-JOBS-001`, criterio `AC-03`.

Incluye:

- Conversion de rango anual a media anual.
- Conversion de abreviatura `k` a EUR anual.
- Conversion de salario mensual a anual con regla demo mensual x 12.
- Marcado de valores no inferibles como "No disponible".
- Conservacion del valor original como `origen`.

## Acceptance criteria coverage

| Criterio | Estado | Evidencia |
|---|---|---|
| Rangos anuales devuelven media | Covered | Test de rango anual |
| Valores `45k` devuelven 45000 | Covered | Test de valor k |
| Mensual se anualiza x 12 | Covered | Test de mensual |
| Vacios y no inferibles devuelven "No disponible" | Covered | Tests de vacio, `None`, `No disponible` y `según valía` |
| Se conserva salario origen | Covered | `SalaryResult.origen` |

## Tests executed

```bash
pytest scripts/normalize/test_salary.py
make test
```

Resultado ejecutado: 8 tests passed.

## Findings

- La regla de mensualizacion x 12 es suficiente para la demo.
- En un proyecto real, debe formalizarse si se usan 12 o 14 pagas.
- No se cubren monedas distintas a EUR.

## Out-of-scope changes

- No se modifica el Excel maestro.
- No se implementa deteccion de duplicados.
- No se anaden dependencias.
- No se implementa app web.

## Decision

Approved with note: formalizar regla de anualización en CT-JOB-01.
