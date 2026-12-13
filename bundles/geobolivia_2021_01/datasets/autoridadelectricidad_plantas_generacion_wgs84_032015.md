---
type: "Dataset"
title: "Generación Electrica 2015"
description: "Localización de plantas generadoras de electricidad según tecnología 2015"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015"
    title: "Ítem archivado en Archive.org (autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015)"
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
      es: "Generación Electrica 2015"
    alt_label:
      - "autoridadelectricidad:PLANTAS_GENERACION_WGS84_032015"
      - "autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015"
  distributions:
    - ref: "https://archive.org/download/autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015/autoridadelectricidad:PLANTAS_GENERACION_WGS84_032015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36208
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Generación Electrica 2015

Localización de plantas generadoras de electricidad según tecnología 2015

## Ficha técnica

- **Capa original:** `autoridadelectricidad:PLANTAS_GENERACION_WGS84_032015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015`](https://archive.org/details/autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015) (`https://archive.org/details/autoridadelectricidad.PLANTAS_GENERACION_WGS84_032015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
