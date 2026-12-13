---
type: "Dataset"
title: "Mapa de inundación SINSAAT"
description: "Mapa de inundación SINSAAT"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.ucr_Inundacion_SINSAAT"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.ucr_Inundacion_SINSAAT)"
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
      es: "Mapa de inundación SINSAAT"
    alt_label:
      - "mddryt:ucr_Inundacion_SINSAAT"
      - "geobolivia_mddryt.ucr_Inundacion_SINSAAT"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.ucr_Inundacion_SINSAAT/mddryt:ucr_Inundacion_SINSAAT.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 447556
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de inundación SINSAAT

Mapa de inundación SINSAAT

## Ficha técnica

- **Capa original:** `mddryt:ucr_Inundacion_SINSAAT`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.ucr_Inundacion_SINSAAT`](https://archive.org/details/geobolivia_mddryt.ucr_Inundacion_SINSAAT)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.ucr_Inundacion_SINSAAT) (`https://archive.org/details/geobolivia_mddryt.ucr_Inundacion_SINSAAT`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
