---
type: "Dataset"
title: "Capas Descubiertas en Geoservidores"
description: "Registro maestro de capas WMS/WFS descubiertas en los geoservidores monitoreados de Bolivia."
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
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/capas.csv"
    title: "Archivo CSV en repositorio (descubrir/capas.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/datasets/datapackage.json"
      sha256: "f5adcb5d0ff10e62743d4f81565416691aade054ec381263982cf21e84542ff7"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/datasets/datapackage.json"
      sha256: "f5adcb5d0ff10e62743d4f81565416691aade054ec381263982cf21e84542ff7"
      format: "application/json"
  distributions:
    - ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/capas.csv"
      media_type: "text/csv"
      format: "csv"
      byte_size: 4480403
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/datos-geograficos-bolivia.md"
---

# Capas Descubiertas en Geoservidores

Registro maestro de capas WMS/WFS descubiertas en los geoservidores monitoreados de Bolivia.[^csv-repo]

El esquema físico de sus 13 columnas reside en `/datasets/datapackage.json` bajo el recurso `capas_descubiertas`.[^dp-indices]

- **Ubicación en repositorio:** `descubrir/capas.csv`
- **Tamaño actual:** 4,480,403 bytes

[^dp-indices]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^csv-repo]: Archivo CSV en repositorio (descubrir/capas.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/capas.csv`).
