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
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/classifications/datapackage.json"
      sha256: "4a82b7961196b4458f77ce7aac8b1b670a8efc3b8d8e6c28b0ad9117f9753f38"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/classifications/datapackage.json"
      sha256: "4a82b7961196b4458f77ce7aac8b1b670a8efc3b8d8e6c28b0ad9117f9753f38"
      format: "application/json"
  distributions:
    - path: "/classifications/geoservidores_bolivia.csv"
      sha256: "6f747d2cdb5bb3f1d18032bad057c59ea59ba4e44d9abfdaf64fca54e1dba321"
      media_type: "text/csv"
      format: "csv"
      byte_size: 9720
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
---

# Clasificador de Geoservidores de Bolivia

Catálogo tabular generado dinámicamente desde `descubrir/directorio.json` y el inventario de bundles hermanos.[^dp-clasificaciones]

Los registros viven en `geoservidores_bolivia.csv` y su esquema físico se declara en `datapackage.json` siguiendo el principio Contract-First.

[^dp-clasificaciones]: Data Package de clasificaciones controladas (`/classifications/datapackage.json`).
