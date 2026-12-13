---
type: "Rule"
title: "Regla de Priorización de Archivado"
description: "Orden de selección de capas evaluadas para descarga WFS y archivado en Archive.org."
tags:
  - "rule"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "codigo-regla"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/evaluar/actualizar.py"
    title: "Evaluador de capas (evaluar/actualizar.py)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/datasets/datasets-evaluados.md"
    - predicate: "skos:related"
      path: "/datasets/paquetes-archivados.md"
---

# Regla de Priorización de Archivado

El archivador consulta `evaluar/datasets.csv` priorizando capas con WFS activo, geometría válida, bajo conteo de errores acumulados y menor tamaño estimado, respetando límites por ejecución para operar de forma incremental en GitHub Actions.[^codigo-regla]

[^codigo-regla]: Evaluador de capas (evaluar/actualizar.py) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/evaluar/actualizar.py`).
