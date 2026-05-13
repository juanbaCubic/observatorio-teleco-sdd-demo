# Design Brief · Observatorio Teleco 2026

En esta demo, **diseno no significa app**. Disenar significa definir los artefactos que hacen que el trabajo sea usable, revisable y evaluable.

El diseno del proyecto debe ayudar a que alumnos, PM y profesor entiendan que datos se recogen, como se interpretan y que evidencia valida cada conclusion.

## Artefactos visuales

| Artefacto | Criterio que cubre | Datos que consume | Evidencia que produce | Rol que lo mantiene |
|---|---|---|---|---|
| Plantilla Excel de ofertas | AC-01, AC-02 | Campos obligatorios de ofertas | Dataset completo y revisable | Equipo G1 · Recoleccion |
| Diccionario de datos | AC-01, AC-04, AC-05 | Schema del dataset | Definicion de campos y valores permitidos | PM / Data Lead |
| Dashboard de mercado laboral | AC-07 | CSV exportado y normalizado | Indicadores por sector, region, modalidad y salario | Equipo de analisis |
| Matriz de postgrados | SP-PG-001 | Catalogo de programas | Comparacion de programas por competencias | Equipo de postgrados |
| Matriz demanda laboral vs competencias de postgrado | AC-07, SP-PG-001 | Ofertas normalizadas y catalogo de postgrados | Gap entre mercado y formacion | Equipo mixto analisis-postgrados |
| Matriz de trazabilidad Requirement -> AC -> Task -> Evidencia | Todos los AC relevantes | Specs, tasks, tests y reportes | Estado auditable del proyecto | Project Manager |

## Criterio docente

Cada artefacto debe poder explicarse en menos de cinco minutos y debe responder a una pregunta de gestion:

- Que dato se necesita?
- Que regla lo hace comparable?
- Que evidencia demuestra que se ha aplicado?
- Que impacto tendria cambiar el alcance?
