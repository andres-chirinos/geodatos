---
type: "Dataset"
title: "Establecimientos educativos turno mañana - Ciudad de El Alto"
description: "Establecimientos educativos diurnos (mañana) de la ciudad de El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Educacion_dia_EA"
    title: "Ítem archivado en Archive.org (ird.Educacion_dia_EA)"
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
      es: "Establecimientos educativos turno mañana - Ciudad de El Alto"
    alt_label:
      - "ird:Educacion_dia_EA"
      - "ird.Educacion_dia_EA"
  distributions:
    - ref: "https://archive.org/download/ird.Educacion_dia_EA/ird:Educacion_dia_EA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11805
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos educativos turno mañana - Ciudad de El Alto

Establecimientos educativos diurnos (mañana) de la ciudad de El Alto

## Ficha técnica

- **Capa original:** `ird:Educacion_dia_EA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Educacion_dia_EA`](https://archive.org/details/ird.Educacion_dia_EA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Educacion_dia_EA) (`https://archive.org/details/ird.Educacion_dia_EA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
