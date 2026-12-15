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
      sha256: "f5a18825cf891a29abbdabb829e94b50df4225fb107e9979741e3c8535e54a38"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/classifications/datapackage.json"
      sha256: "f5a18825cf891a29abbdabb829e94b50df4225fb107e9979741e3c8535e54a38"
      format: "application/json"
  distributions:
    - path: "/classifications/geoservidores_bolivia.csv"
      sha256: "382d438ffa8926321ddcf3915cd3a2f6ae752fddc4e1db234af7849bbe025418"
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
