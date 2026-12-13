---
type: "Rule"
title: "Regla de Inferencia de CRS para Bolivia"
description: "Criterios geométricos para inferir y validar el sistema de referencia espacial contra el territorio boliviano."
tags:
  - "rule"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "codigo-regla"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/crs.py"
    title: "Implementación de inferencia de CRS (archivar/crs.py)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/classifications/sistemas_referencia_bolivia.md"
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
---

# Regla de Inferencia de CRS para Bolivia

Cuando una capa carece de CRS válido o declara `EPSG:4326` con coordenadas métricas, el pipeline evalúa candidatos (`EPSG:4326`, `EPSG:32719`, `EPSG:32720`, `EPSG:32721`, `EPSG:3857`) comprobando la intersección espacial con el límite oficial de Bolivia (`archivar/limite_bolivia.geojson`). Si ningún candidato coincide de forma consistente, la capa se registra como omitida por motivo `crs`.[^codigo-regla]

[^codigo-regla]: Implementación de inferencia de CRS (archivar/crs.py) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/crs.py`).
