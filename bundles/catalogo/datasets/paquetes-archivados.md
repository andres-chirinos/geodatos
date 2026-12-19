---
type: "Dataset"
title: "Paquetes Vectoriales Archivados en Archive.org"
description: "Índice completo de datasets vectoriales archivados en Archive.org con tamaños, hash y estado de normalización."
tags:
  - "dataset"
  - "indice"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "dp-indices"
    resource: "/datasets/datapackage.json"
    title: "Data Package de índices tabulares de geodatos"
  - id: "csv-repo"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/paquetes.csv"
    title: "Archivo CSV en repositorio (archivar/paquetes.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/datasets/datapackage.json"
      sha256: "895394d92578212cf14c54170e06337d9ead9b0e629934f61a7bea3956cbc725"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/datasets/datapackage.json"
      sha256: "895394d92578212cf14c54170e06337d9ead9b0e629934f61a7bea3956cbc725"
      format: "application/json"
  distributions:
    - ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/paquetes.csv"
      media_type: "text/csv"
      format: "csv"
      byte_size: 3645575
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/datos-geograficos-bolivia.md"
---

# Paquetes Vectoriales Archivados en Archive.org

Índice completo de datasets vectoriales archivados en Archive.org con tamaños, hash y estado de normalización.[^csv-repo]

El esquema físico de sus 17 columnas reside en `/datasets/datapackage.json` bajo el recurso `paquetes_archivados`.[^dp-indices]

- **Ubicación en repositorio:** `archivar/paquetes.csv`
- **Tamaño actual:** 3,645,575 bytes

[^dp-indices]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^csv-repo]: Archivo CSV en repositorio (archivar/paquetes.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/paquetes.csv`).
