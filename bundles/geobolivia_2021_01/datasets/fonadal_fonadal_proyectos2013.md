---
type: "Dataset"
title: "Proyectos del Programa de Apoyo a la Producción Sectorial 2013"
description: "Localización de proyectos del Programa de Apoyo a la Producción Sectorial - FONADAL"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fonadal.fonadal_proyectos2013"
    title: "Ítem archivado en Archive.org (geobolivia_fonadal.fonadal_proyectos2013)"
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
      es: "Proyectos del Programa de Apoyo a la Producción Sectorial 2013"
    alt_label:
      - "fonadal:fonadal_proyectos2013"
      - "geobolivia_fonadal.fonadal_proyectos2013"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fonadal.fonadal_proyectos2013/fonadal:fonadal_proyectos2013.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357654
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Proyectos del Programa de Apoyo a la Producción Sectorial 2013

Localización de proyectos del Programa de Apoyo a la Producción Sectorial - FONADAL

## Ficha técnica

- **Capa original:** `fonadal:fonadal_proyectos2013`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fonadal.fonadal_proyectos2013`](https://archive.org/details/geobolivia_fonadal.fonadal_proyectos2013)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fonadal.fonadal_proyectos2013) (`https://archive.org/details/geobolivia_fonadal.fonadal_proyectos2013`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
