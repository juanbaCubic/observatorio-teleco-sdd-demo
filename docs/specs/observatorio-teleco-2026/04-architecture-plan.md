# ADR-001 · Formato maestro del dataset

**Status:** Accepted  
**Spec:** SP-JOBS-001  
**Date:** 2026-03-11  
**Decision makers:** PM + profesor/directores

## Contexto

El Observatorio Teleco 2026 necesita un formato de trabajo que sea facil de editar por alumnos, revisable por profesores y compatible con analisis reproducible.

El dataset se alimenta manualmente a partir de fuentes publicas de empleo. No se usaran APIs externas ni scraping en esta demo.

## Opciones consideradas

| Opcion | Ventajas | Inconvenientes |
|---|---|---|
| A. Excel compartido en Teams | Familiar para alumnos, auditable, compatible con revision docente | Requiere disciplina de edicion y control de versiones |
| B. Google Sheets | Colaborativo y accesible | Menor alineacion con el entorno institucional si Teams es obligatorio |
| C. CSV versionado en repo | Reproducible, facil de testear y revisar | Menos comodo para edicion manual por perfiles no tecnicos |
| D. SQLite | Robusto para consultas y consistencia | Sobredimensionado para la fase docente inicial |

## Decision

Usar Excel compartido en Teams como fuente operativa de trabajo y exportacion periodica a CSV para analisis reproducible.

## Consecuencias positivas

- Compatible con flujo de clase.
- Auditable por directores/profesores.
- Facil de usar por perfiles no tecnicos.
- Compatible con Excel avanzado y Power BI.

## Consecuencias negativas

- Requiere disciplina de edicion.
- Riesgo de errores manuales.
- La reproducibilidad exige exportacion controlada a CSV.

## Implicacion para la demo

El repositorio incluye `data/offers_raw.csv` como exportacion controlada de ejemplo. La implementacion de `T-JOBS-004` no modifica el Excel maestro; solo demuestra la regla de normalizacion que deberia aplicarse al dataset exportado.
