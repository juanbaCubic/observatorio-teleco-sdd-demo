# Observatorio Teleco 2026 · Contexto

El Observatorio Teleco 2026 es un proyecto docente en el que los alumnos analizan la relacion entre el mercado laboral de Ingenieria de Telecomunicacion y la oferta formativa de postgrados.

El trabajo combina busqueda de datos, normalizacion, analisis y presentacion de conclusiones. La demo se centra en un unico caso: normalizar salarios de ofertas de empleo para que puedan compararse.

## Lineas del proyecto

1. **Observatorio laboral**
   - Recopila ofertas de empleo.
   - Normaliza campos como salario, modalidad, sector, experiencia y tecnologias.
   - Produce indicadores sobre demanda, regiones, sectores y competencias.

2. **Catalogo de postgrados**
   - Recopila masters, titulos propios y programas especializados.
   - Clasifica competencias, modalidad, coste, duracion y oficialidad.
   - Permite comparar la oferta formativa con la demanda real del mercado.

## Problema de coordinacion

El proyecto tiene riesgo de volverse dificil de gobernar porque participan muchos alumnos y se usan muchas fuentes. Cada fuente puede tener formatos distintos, criterios incompletos y niveles de calidad diferentes.

Los principales riesgos son:

- Muchas fuentes.
- Muchos alumnos editando informacion.
- Formatos heterogeneos.
- Riesgo de datos no comparables.
- Riesgo de conclusiones no trazables.

Si cada equipo decide sus propios criterios, el informe final puede parecer completo pero no ser auditable.

## Objetivo de SDD

Spec Driven Development convierte cada parte del trabajo en una cadena de artefactos verificables: una necesidad se expresa como spec, se concreta en criterios de aceptacion, se implementa mediante tasks y se valida con evidencias.

“SDD convierte un trabajo colaborativo, ambiguo y basado en datos dispersos en un proyecto gobernado, trazable y evaluable.”
