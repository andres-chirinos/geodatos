---
type: "Concept"
title: "Catálogo STAC de Bolivia"
description: "Jerarquía estática STAC 1.1.0 que describe fuentes y colecciones vectoriales archivadas."
tags:
  - "concept"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "fuente-repo"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/stac.py"
    title: "Módulo generador del catálogo STAC"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "generic"
  labels:
    pref_label:
      es: "Catálogo STAC de Bolivia"
    alt_label:
      - "STAC 1.1.0"
      - "catalog.json"
  relations:
    - predicate: "skos:broader"
      path: "/concepts/datos-geograficos-bolivia.md"
    - predicate: "skos:related"
      path: "/concepts/geoparquet-bolivia.md"
---

# Catálogo STAC de Bolivia

El repositorio publica un catálogo raíz `archivar/catalog.json`, un catálogo por proveedor y una colección STAC (`collection.json`) por cada capa perfilada con enlaces a GeoParquet, Data Package y PMTiles.[^fuente-repo]

[^fuente-repo]: Módulo generador del catálogo STAC (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/stac.py`).
