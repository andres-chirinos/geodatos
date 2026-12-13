---
type: "Dataset"
title: "Subestaciones eléctricas 2016"
description: "Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a marzo del año 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.subestaciones)"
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
      es: "Subestaciones eléctricas 2016"
    alt_label:
      - "autoridadelectricidad:subestaciones"
      - "geobolivia_autoridadelectricidad.subestaciones"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.subestaciones/autoridadelectricidad:subestaciones.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61747
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Subestaciones eléctricas 2016

Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a marzo del año 2016.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:subestaciones`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.subestaciones`](https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.subestaciones) (`https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
