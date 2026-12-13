---
type: "Dataset"
title: "Catálogo Histórico GeoBolivia 2021"
description: "Índice de las 1.247 capas históricas rescatadas de GeoBolivia en abril de 2021 y preservadas en Archive.org."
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
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Archivo CSV en repositorio (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "data"
  metadata:
    - standard: "datapackage/2.0"
      path: "/datasets/datapackage.json"
      sha256: "be855f066652576ed8d5d33b4811893537109e6338d6ab0ad88f6ec05df8dafa"
      format: "application/json"
  contracts:
    - standard: "tableschema/datapackage"
      path: "/datasets/datapackage.json"
      sha256: "be855f066652576ed8d5d33b4811893537109e6338d6ab0ad88f6ec05df8dafa"
      format: "application/json"
  distributions:
    - ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
      media_type: "text/csv"
      format: "csv"
      byte_size: 629501
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/datos-geograficos-bolivia.md"
---

# Catálogo Histórico GeoBolivia 2021

Índice de las 1.247 capas históricas rescatadas de GeoBolivia en abril de 2021 y preservadas en Archive.org.[^csv-repo]

El esquema físico de sus 13 columnas reside en `/datasets/datapackage.json` bajo el recurso `catalogo_geobolivia_2021`.[^dp-indices]

- **Ubicación en repositorio:** `archivar/geobolivia_2021/catalogo.csv`
- **Tamaño actual:** 629,501 bytes

[^dp-indices]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^csv-repo]: Archivo CSV en repositorio (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
