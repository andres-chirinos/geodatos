---
type: "Dataset"
title: "Red vial completa"
description: "Red de vías completa de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.red_vial_completa"
    title: "Ítem archivado en Archive.org (geobolivia_ird.red_vial_completa)"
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
      es: "Red vial completa"
    alt_label:
      - "ird:red_vial_completa"
      - "geobolivia_ird.red_vial_completa"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.red_vial_completa/ird:red_vial_completa.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9214802
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red vial completa

Red de vías completa de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:red_vial_completa`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.red_vial_completa`](https://archive.org/details/geobolivia_ird.red_vial_completa)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.red_vial_completa) (`https://archive.org/details/geobolivia_ird.red_vial_completa`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
