---
type: "Rule"
title: "Regla de Generación de Teselas PMTiles"
description: "Criterios para compilar teselas vectoriales PMTiles a partir de capas GeoParquet normalizadas."
tags:
  - "rule"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "codigo-regla"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/pmtiles.py"
    title: "Módulo generador PMTiles (archivar/pmtiles.py)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/concepts/teselas-vectoriales-pmtiles.md"
    - predicate: "skos:related"
      path: "/classifications/motivos_omision_normalizacion.md"
---

# Regla de Generación de Teselas PMTiles

Tras normalizar `dataset.geoparquet`, se genera `dataset.pmtiles` para previsualización web sin servidor intermedio, se sube al ítem de Archive.org y se registra `bytes_pmtiles` en `archivar/paquetes.csv` y como activo `visual` en `collection.json`.[^codigo-regla]

[^codigo-regla]: Módulo generador PMTiles (archivar/pmtiles.py) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/pmtiles.py`).
