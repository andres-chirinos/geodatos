---
type: "Dataset"
title: "Datasets Evaluados para Archivado"
description: "Estado de evaluación, disponibilidad WFS, conteo de errores y prioridad de archivado por capa."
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
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/evaluar/datasets.csv"
    title: "Archivo CSV en repositorio (evaluar/datasets.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/datasets/datapackage.json"
      sha256: "27bb5b82e927cb4b89d03829b0a47e300ae6e8c85d2fedbea3a5231d4c8a52b3"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/datasets/datapackage.json"
      sha256: "27bb5b82e927cb4b89d03829b0a47e300ae6e8c85d2fedbea3a5231d4c8a52b3"
      format: "application/json"
  distributions:
    - ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/evaluar/datasets.csv"
      media_type: "text/csv"
      format: "csv"
      byte_size: 2912146
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/datos-geograficos-bolivia.md"
---

# Datasets Evaluados para Archivado

Estado de evaluación, disponibilidad WFS, conteo de errores y prioridad de archivado por capa.[^csv-repo]

El esquema físico de sus 15 columnas reside en `/datasets/datapackage.json` bajo el recurso `datasets_evaluados`.[^dp-indices]

- **Ubicación en repositorio:** `evaluar/datasets.csv`
- **Tamaño actual:** 2,912,146 bytes

[^dp-indices]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^csv-repo]: Archivo CSV en repositorio (evaluar/datasets.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/evaluar/datasets.csv`).
