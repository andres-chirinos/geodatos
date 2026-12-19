---
type: "Classification"
title: "Clasificador de Geoservidores de Bolivia"
description: "Lista controlada de 52 geoservidores institucionales registrados en geodatos con su estado OGC y mapeo a bundles hermanos."
resource: "/classifications/geoservidores_bolivia.csv"
tags:
  - "classification"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "dp-clasificaciones"
    resource: "/classifications/datapackage.json"
    title: "Data Package de clasificaciones controladas"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/classifications/datapackage.json"
      sha256: "a2e887e89d4030c20ac15e9f05ec44449bc26ff835599629db6b2def1b762667"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/classifications/datapackage.json"
      sha256: "a2e887e89d4030c20ac15e9f05ec44449bc26ff835599629db6b2def1b762667"
      format: "application/json"
  distributions:
    - path: "/classifications/geoservidores_bolivia.csv"
      sha256: "0512d37681dfbeabc899deb5703728ffb4358bf3667d83d31b38374b234553c7"
      media_type: "text/csv"
      format: "csv"
      byte_size: 9718
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
---

# Clasificador de Geoservidores de Bolivia

Catálogo tabular generado dinámicamente desde `descubrir/directorio.json` y el inventario de bundles hermanos.[^dp-clasificaciones]

Los registros viven en `geoservidores_bolivia.csv` y su esquema físico se declara en `datapackage.json` siguiendo el principio Contract-First.

[^dp-clasificaciones]: Data Package de clasificaciones controladas (`/classifications/datapackage.json`).
