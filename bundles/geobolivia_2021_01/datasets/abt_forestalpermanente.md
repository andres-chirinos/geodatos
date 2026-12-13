---
type: "Dataset"
title: "Tierras de produccion forestal permanente 2001"
description: "Publicado por la Superintendencia Forestal en 2001."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abt.ForestalPermanente"
    title: "Ítem archivado en Archive.org (geobolivia_abt.ForestalPermanente)"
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
      es: "Tierras de produccion forestal permanente 2001"
    alt_label:
      - "abt:ForestalPermanente"
      - "geobolivia_abt.ForestalPermanente"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abt.ForestalPermanente/abt:ForestalPermanente.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2426454
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tierras de produccion forestal permanente 2001

Publicado por la Superintendencia Forestal en 2001.

## Ficha técnica

- **Capa original:** `abt:ForestalPermanente`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abt.ForestalPermanente`](https://archive.org/details/geobolivia_abt.ForestalPermanente)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abt.ForestalPermanente) (`https://archive.org/details/geobolivia_abt.ForestalPermanente`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
