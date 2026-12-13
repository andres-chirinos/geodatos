---
type: "Classification"
title: "Sistemas de Referencia Espacial de Bolivia (EPSG)"
description: "Lista controlada de códigos EPSG utilizados en la inferencia y normalización espacial de capas bolivianas."
resource: "/classifications/sistemas_referencia_bolivia.csv"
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
      sha256: "2f234ea783a815cb948e1d044dc968ec03e6e09acf062385eb586c1d3c407610"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/classifications/datapackage.json"
      sha256: "2f234ea783a815cb948e1d044dc968ec03e6e09acf062385eb586c1d3c407610"
      format: "application/json"
  distributions:
    - path: "/classifications/sistemas_referencia_bolivia.csv"
      sha256: "1269b20e4ed0a6621e9070526a5ecdfe062f98e6dfd620bd0b34344e96219462"
      media_type: "text/csv"
      format: "csv"
      byte_size: 869
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "skos:related"
      ref: "epsg:4326"
---

# Sistemas de Referencia Espacial de Bolivia (EPSG)

Incluye `EPSG:4326` (salida canónica), las zonas UTM `EPSG:32719`, `EPSG:32720` y `EPSG:32721` que cubren Bolivia y `EPSG:3857` para teselas web.[^dp-clasificaciones]

Los registros viven en `sistemas_referencia_bolivia.csv` y su esquema físico se declara en `datapackage.json` siguiendo el principio Contract-First.

[^dp-clasificaciones]: Data Package de clasificaciones controladas (`/classifications/datapackage.json`).
