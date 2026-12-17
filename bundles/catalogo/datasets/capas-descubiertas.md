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
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/datasets/datapackage.json"
      sha256: "16c88016372938f8b6388d263e4fe6578a1a732beb08a1e365373eb16ad1cb39"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/datasets/datapackage.json"
      sha256: "16c88016372938f8b6388d263e4fe6578a1a732beb08a1e365373eb16ad1cb39"
      format: "application/json"
  distributions:
    - ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/capas.csv"
      media_type: "text/csv"
      format: "csv"
      byte_size: 4493456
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
- **Tamaño actual:** 4,493,456 bytes

[^dp-indices]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^csv-repo]: Archivo CSV en repositorio (descubrir/capas.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/capas.csv`).
