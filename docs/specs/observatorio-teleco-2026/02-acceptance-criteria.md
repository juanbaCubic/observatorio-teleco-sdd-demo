# Criterios de aceptacion detallados

Este documento desarrolla criterios de aceptacion de `SP-JOBS-001`, con foco en `AC-03` y `AC-06`.

## AC-03 · Normalizacion de salario

**Given** una oferta con salario en formato rango anual, mensual, abreviado o ausente  
**When** el equipo guarda la oferta en el dataset maestro  
**Then** el sistema genera un campo `salario_bruto_anual_eur` comparable  
**And** conserva el campo `salario_origen`  
**And** marca como "No disponible" los casos no inferibles.

### Casos esperados

| salario_origen | resultado esperado |
|---|---:|
| 38.000–46.000 € | 42000 |
| 3000 €/mes | 36000 |
| 45k | 45000 |
| No disponible | No disponible |
| según valía | No disponible |
| vacío | No disponible |

Para esta demo se usa la regla mensual x 12. En un proyecto real, esta regla deberia formalizarse en `CT-JOB-01`, indicando si se usan 12, 14 pagas, bonus, variable o salario total anual equivalente.

## AC-06 · Deteccion de duplicados

La deteccion de duplicados se aplica para evitar que una misma oferta sesgue indicadores de demanda, sector o salario.

Reglas minimas:

- Una oferta es duplicada exacta si tiene la misma URL que otra oferta ya registrada.
- Una oferta puede ser duplicada si empresa y puesto son similares aunque la URL cambie.
- Los duplicados no exactos requieren revision humana antes de eliminarse o fusionarse.

Evidencia esperada:

- Listado de duplicados exactos.
- Listado de posibles duplicados.
- Decision humana documentada para cada caso no exacto.
