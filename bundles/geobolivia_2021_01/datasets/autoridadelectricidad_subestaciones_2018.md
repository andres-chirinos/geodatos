---
type: "Dataset"
title: "Subestaciones Eléctricas Bolivia 2018"
description: "Muestra las subestaciones eléctricas en el territorio nacional, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE), con datos actualizados a marzo del año 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones_2018"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.subestaciones_2018)"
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
      es: "Subestaciones Eléctricas Bolivia 2018"
    alt_label:
      - "autoridadelectricidad:subestaciones_2018"
      - "geobolivia_autoridadelectricidad.subestaciones_2018"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.subestaciones_2018/autoridadelectricidad:subestaciones_2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62189
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Subestaciones Eléctricas Bolivia 2018

Muestra las subestaciones eléctricas en el territorio nacional, a escala 1:4.500.000.  Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE), con datos actualizados a marzo del año 2018.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:subestaciones_2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.subestaciones_2018`](https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones_2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.subestaciones_2018) (`https://archive.org/details/geobolivia_autoridadelectricidad.subestaciones_2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
