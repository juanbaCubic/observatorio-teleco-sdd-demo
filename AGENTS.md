# AGENTS.md

Contexto persistente para futuros agentes que trabajen en esta demo.

## Proyecto

Proyecto docente: **Observatorio Teleco 2026**.

El repositorio demuestra Spec Driven Development sobre una vertical slice concreta del Observatorio Laboral para Ingenieros de Telecomunicacion y su relacion con un Catalogo de Postgrados.

## Reglas de trabajo

- No construir app web.
- No crear frontend.
- Trabajar con specs vivas en Markdown.
- Usar Python y `pytest`.
- No modificar archivos fuera de la task asignada.
- Mantener trazabilidad:
  Requirement -> Acceptance Criteria -> Task -> Artefacto -> Evidencia -> Estado.
- Priorizar claridad docente sobre sofisticacion tecnica.
- No anadir dependencias sin justificacion explicita.
- No usar APIs externas.
- No hacer scraping.
- No tratar datos personales.
- Si una regla de negocio es ambigua, detenerse y senalarlo.

## Vertical slice actual

Task principal implementada:

**T-JOBS-004 · Normalizar campo salario**

Referencia:

- Spec: `SP-JOBS-001`
- Acceptance criteria: `AC-03`
- Contract: `CT-JOB-01`
- Implementacion: `scripts/normalize/salary.py`
- Tests: `scripts/normalize/test_salary.py`

## Criterio de calidad

Una modificacion solo debe considerarse lista si deja claro:

- Que requirement cubre.
- Que criterio de aceptacion valida.
- Que task ejecuta.
- Que artefacto cambia.
- Que evidencia existe.
- Que impacto tendria un cambio posterior.
