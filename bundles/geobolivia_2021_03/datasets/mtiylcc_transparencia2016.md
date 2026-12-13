---
type: "Dataset"
title: "Localización de Oficinas del Ministerio de Transparencia, 2016"
description: "Ubicación de las oficinas para la atención ciudadana del Ministerio de Transparencia Institucional y Lucha Contra la Corrupción, información actualizada a septiembre del 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mtiylcc.transparencia2016"
    title: "Ítem archivado en Archive.org (geobolivia_mtiylcc.transparencia2016)"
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
      es: "Localización de Oficinas del Ministerio de Transparencia, 2016"
    alt_label:
      - "mtiylcc:transparencia2016"
      - "geobolivia_mtiylcc.transparencia2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mtiylcc.transparencia2016/mtiylcc:transparencia2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3730
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Oficinas del Ministerio de Transparencia, 2016

Ubicación de las oficinas para la atención ciudadana del Ministerio de Transparencia Institucional y Lucha Contra la Corrupción, información actualizada a septiembre del 2016.

## Ficha técnica

- **Capa original:** `mtiylcc:transparencia2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mtiylcc.transparencia2016`](https://archive.org/details/geobolivia_mtiylcc.transparencia2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mtiylcc.transparencia2016) (`https://archive.org/details/geobolivia_mtiylcc.transparencia2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
