# SP-JOBS-001 · Dataset de ofertas de empleo

**Status:** Draft  
**Owner:** Equipo G1 · Recolección  
**Reviewer:** Project Manager / Profesor  
**Last reviewed:** 2026-03-11

## 1. Objetivo

Crear un dataset maestro de ofertas de empleo para Ingenieros de Telecomunicacion que permita analizar demanda laboral, sectores, regiones, tecnologias, modalidad, experiencia y salarios de forma comparable.

## 2. Usuarios

- Alumnos del equipo de recoleccion.
- Alumnos del equipo de analisis.
- Project Manager del trabajo.
- Profesor/directores del proyecto.
- Equipo responsable del catalogo de postgrados.

## 3. In scope

- Registrar ofertas de empleo no personales.
- Normalizar campos obligatorios.
- Mantener enlace a la fuente.
- Preparar el dataset para analisis reproducible.
- Detectar duplicados exactos y posibles duplicados.
- Conservar el valor original de campos interpretados.

## 4. Out of scope

- Scraping automatico.
- Tratamiento de datos personales.
- Construccion de app web.
- Integraciones con APIs externas.
- Prediccion salarial.
- Clasificacion automatica avanzada.

## 5. Historias de usuario

- Como alumno de recoleccion, quiero registrar una oferta con campos obligatorios para que el dataset sea completo.
- Como analista, quiero comparar salarios en bruto anual EUR para calcular indicadores consistentes.
- Como PM, quiero detectar duplicados para evitar sesgos en el informe.
- Como profesor, quiero revisar la trazabilidad para evaluar el trabajo realizado.

## 6. Reglas de negocio

- Toda oferta debe conservar `source` y `url`.
- Si un dato no aparece en la fuente, se registra como `No disponible`.
- El salario original se conserva como `salario_origen`.
- El salario comparable se expresa como bruto anual en euros o `No disponible`.
- La modalidad se codifica con una taxonomia cerrada.
- El sector se selecciona desde una taxonomia cerrada.
- Los duplicados exactos se detectan por URL.

## 7. Criterios de aceptacion

- **AC-01:** Cada oferta contiene fuente, enlace, empresa, puesto, ciudad/región, país, modalidad, sector, salario, experiencia, titulación, idiomas, tecnologías, fecha de extracción y observaciones.
- **AC-02:** Ningún campo obligatorio queda vacío; si no aparece el dato, se marca como "No disponible".
- **AC-03:** El salario se normaliza a bruto anual en euros o "No disponible".
- **AC-04:** La modalidad se codifica como presencial, híbrida, remoto o no disponible.
- **AC-05:** El sector se elige desde una taxonomía cerrada.
- **AC-06:** Las ofertas duplicadas se detectan por URL y similitud de empresa/puesto.
- **AC-07:** El dataset queda preparado para extraer al menos 5 indicadores.

## 8. Requisitos no funcionales

- El dataset debe poder auditarse.
- Las reglas deben ser comprensibles por alumnos no tecnicos.
- La validacion debe poder ejecutarse localmente.
- Las transformaciones deben ser reproducibles.
- No se deben anadir dependencias sin justificacion.

## 9. Supuestos y preguntas abiertas

- El salario mensual se anualiza con regla demo mensual x 12.
- En un proyecto real, la anualizacion deberia formalizarse en `CT-JOB-01`.
- Queda pendiente definir si los salarios con variable o bonus se excluyen o se separan.
- Queda pendiente decidir si se admiten ofertas europeas con otras monedas.

## 10. Estado y trazabilidad

Esta spec se encuentra en estado Draft. La vertical slice `T-JOBS-004` implementa `AC-03` y se valida mediante `pytest scripts/normalize/test_salary.py`.
