# Tasks · Observatorio Teleco 2026

## T-JOBS-004 · Normalizar campo salario

**Status:** Ready  
**Owner:** Codex  
**Reviewer:** Docente / Tech Lead  
**Spec reference:** SP-JOBS-001 · AC-03  
**Contract:** CT-JOB-01

### Goal

Implementar una funcion que convierta cadenas de salario heterogeneas a `salario_bruto_anual_eur` o "No disponible".

### Files likely affected

- `scripts/normalize/salary.py`
- `scripts/normalize/test_salary.py`

### Acceptance criteria

- Rangos tipo "38.000–46.000 €" devuelven la media anual.
- Valores tipo "45k" devuelven 45000.
- Valores mensuales se anualizan con regla demo mensual x 12.
- Valores vacios, "No disponible" o "según valía" devuelven "No disponible".
- Se conserva la posibilidad de mantener `salario_origen`.

### Validation

```bash
pytest scripts/normalize/test_salary.py
```

### Do not

- No modificar el Excel maestro.
- No tocar otros campos del schema.
- No añadir dependencias nuevas.
- Si la regla de anualizacion es ambigua, detenerse y preguntar.

## Tasks resumidas

| Task | Descripcion | Status |
|---|---|---|
| T-JOBS-001 | Crear plantilla Excel con campos obligatorios. | Ready |
| T-JOBS-002 | Crear diccionario de datos. | Ready |
| T-JOBS-003 | Definir taxonomia de sectores. | Ready |
| T-JOBS-005 | Detectar duplicados. | Ready |
| T-AN-001 | Calcular ofertas por sector. | Ready |
| T-AN-002 | Calcular ofertas por region. | Ready |
| T-AN-003 | Calcular salario medio por sector. | In progress |
| T-PG-001 | Crear catalogo de postgrados. | Ready |
| T-PG-002 | Validar oficialidad / titulo propio. | Ready |
| T-REP-001 | Crear plantilla de Informe 1. | Ready |
