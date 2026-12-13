---
type: "Dataset"
title: "Mapa de Tasa Neta de Migracion por Provincias (1995-2000)"
description: "Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.SaldoMigratorio"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.SaldoMigratorio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Tasa Neta de Migracion por Provincias (1995-2000)"
    alt_label:
      - "mdpdd:SaldoMigratorio"
      - "geobolivia_mdpdd.SaldoMigratorio"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.SaldoMigratorio/mdpdd:SaldoMigratorio.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1701690
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Tasa Neta de Migracion por Provincias (1995-2000)

Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002

## Ficha técnica

- **Capa original:** `mdpdd:SaldoMigratorio`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.SaldoMigratorio`](https://archive.org/details/geobolivia_mdpdd.SaldoMigratorio)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.SaldoMigratorio) (`https://archive.org/details/geobolivia_mdpdd.SaldoMigratorio`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
