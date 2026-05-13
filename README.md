# Observatorio Teleco 2026 · Demo SDD

Esta demo es un repositorio docente pequeño para explicar Spec Driven Development aplicado al caso "Observatorio Teleco 2026" en una asignatura de Gestion de Proyectos.

La vertical slice implementada es:

**T-JOBS-004: normalizar el campo salario de ofertas de empleo para que pueda analizarse de forma comparable.**

El objetivo no es construir una aplicacion, sino mostrar como una decision tecnica pequena puede quedar conectada con una cadena completa de trabajo:

Idea -> Spec -> ADR -> Diseno -> Task -> Implementacion -> Tests -> Trazabilidad -> Validation Report -> Change Request

> "Lo importante no es que hayamos normalizado salarios. Lo importante es que ahora sabemos de donde viene ese trabajo, que criterio cumple, que evidencia lo valida, que cambio generaria impacto y quien tiene que aprobarlo."

## Que contiene

- Una spec viva del dataset de ofertas de empleo.
- Criterios de aceptacion desarrollados para salario y duplicados.
- Un ADR sobre el formato maestro del dataset.
- Un brief de diseno orientado a artefactos docentes, no a una app web.
- Una task implementable y validable: `T-JOBS-004`.
- Codigo Python simple para normalizar salarios.
- Tests con `pytest`.
- Matriz de trazabilidad.
- Validation report.
- Change request para discutir impacto de alcance.

## Instalacion

Desde la raiz del repositorio:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

La unica dependencia externa declarada es `pytest`.

## Ejecutar tests

```bash
pytest scripts/normalize/test_salary.py
```

Tambien puede ejecutarse:

```bash
make test
```

## Como usarla en clase

1. Empieza por `docs/specs/observatorio-teleco-2026/00-context.md`.
2. Lee la spec `01-spec.md` y localiza `AC-03`.
3. Abre `02-acceptance-criteria.md` para ver los casos esperados.
4. Revisa el ADR en `04-architecture-plan.md`.
5. Conecta la task `T-JOBS-004` en `06-tasks.md` con el codigo en `scripts/normalize/salary.py`.
6. Ejecuta los tests.
7. Comprueba la matriz de trazabilidad en `07-traceability-matrix.md`.
8. Cierra con el validation report y el change request.

La discusion recomendada es preguntar al grupo: si manana se anaden ofertas europeas, que artefactos cambian y quien debe aprobar el cambio?
