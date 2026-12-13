---
type: "Dataset"
title: "Iglesias y parroquias de las ciudades de La Paz y El Alto"
description: "Localización de las iglesias y parroquias de las ciudades de La Paz y El Alto."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.iglesias_lpz_elalto"
    title: "Ítem archivado en Archive.org (GobMunicipal.iglesias_lpz_elalto)"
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
      es: "Iglesias y parroquias de las ciudades de La Paz y El Alto"
    alt_label:
      - "GobMunicipal:iglesias_lpz_elalto"
      - "GobMunicipal.iglesias_lpz_elalto"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.iglesias_lpz_elalto/GobMunicipal:iglesias_lpz_elalto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44602
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Iglesias y parroquias de las ciudades de La Paz y El Alto

Localización de las iglesias y parroquias de las ciudades de La Paz y El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:iglesias_lpz_elalto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.iglesias_lpz_elalto`](https://archive.org/details/GobMunicipal.iglesias_lpz_elalto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.iglesias_lpz_elalto) (`https://archive.org/details/GobMunicipal.iglesias_lpz_elalto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
