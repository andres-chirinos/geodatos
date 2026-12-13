---
type: "Classification"
title: "Motivos de Omisión en Normalización"
description: "Taxonomía controlada de motivos (`crs`, `geometria`, `pmtiles`) por los que un dataset se omite durante la normalización."
resource: "/classifications/motivos_omision_normalizacion.csv"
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
      sha256: "b763ff677179c46c4c7756dad6499f8df645459b7541970aeb58601e421a03ec"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/classifications/datapackage.json"
      sha256: "b763ff677179c46c4c7756dad6499f8df645459b7541970aeb58601e421a03ec"
      format: "application/json"
  distributions:
    - path: "/classifications/motivos_omision_normalizacion.csv"
      sha256: "b8d6d83ee14da0150a002e935087a2724e192ac0c48234a5c48ae9b5f7486bca"
      media_type: "text/csv"
      format: "csv"
      byte_size: 510
  relations:
    - predicate: "skos:related"
      path: "/rules/normalizacion-geoparquet.md"
---

# Motivos de Omisión en Normalización

Gobierna el campo `tipo` en `archivar/normalizar_omitidos.csv` y se enlaza con la regla de normalización GeoParquet.[^dp-clasificaciones]

Los registros viven en `motivos_omision_normalizacion.csv` y su esquema físico se declara en `datapackage.json` siguiendo el principio Contract-First.

[^dp-clasificaciones]: Data Package de clasificaciones controladas (`/classifications/datapackage.json`).
