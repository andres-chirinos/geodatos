---
type: "Concept"
title: "Distribución GeoParquet Normalizada"
description: "Formato columnar nativo en la nube utilizado para almacenar capas vectoriales en EPSG:4326 con columna bbox."
tags:
  - "concept"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "fuente-repo"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geoparquet.py"
    title: "Módulo de normalización GeoParquet en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "generic"
  labels:
    pref_label:
      es: "Distribución GeoParquet Normalizada"
    alt_label:
      - "GeoParquet"
      - "dataset.geoparquet"
  relations:
    - predicate: "skos:broader"
      path: "/concepts/datos-geograficos-bolivia.md"
    - predicate: "skos:related"
      path: "/rules/normalizacion-geoparquet.md"
---

# Distribución GeoParquet Normalizada

Cada capa normalizada se almacena como `dataset.geoparquet` en `EPSG:4326` con metadatos GeoParquet y columna `bbox` para consultas parciales eficientes vía DuckDB o motores espaciales sin descargar el archivo completo.[^fuente-repo]

[^fuente-repo]: Módulo de normalización GeoParquet en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geoparquet.py`).
