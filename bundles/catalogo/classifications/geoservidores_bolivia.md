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
      sha256: "4d2672f12f3aa72949688b4d38b8f079633dd2463775651ce94d1e910bd4a4de"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/classifications/datapackage.json"
      sha256: "4d2672f12f3aa72949688b4d38b8f079633dd2463775651ce94d1e910bd4a4de"
      format: "application/json"
  distributions:
    - path: "/classifications/geoservidores_bolivia.csv"
      sha256: "b6a08b33b1b8aff5301a2231f11f73644992ed384a3e8fc9c4cd3628a973251e"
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
