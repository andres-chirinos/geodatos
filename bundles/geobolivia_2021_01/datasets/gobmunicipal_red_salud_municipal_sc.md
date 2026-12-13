---
type: "Dataset"
title: "Hospitales y centros médicos del Municipio de Santa Cruz de la Sierra 2017"
description: "Localiza los hospitales y centros médicos que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.red_salud_municipal_sc"
    title: "Ítem archivado en Archive.org (GobMunicipal.red_salud_municipal_sc)"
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
      es: "Hospitales y centros médicos del Municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "GobMunicipal:red_salud_municipal_sc"
      - "GobMunicipal.red_salud_municipal_sc"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.red_salud_municipal_sc/GobMunicipal:red_salud_municipal_sc.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5879
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Hospitales y centros médicos del Municipio de Santa Cruz de la Sierra 2017

Localiza los hospitales y centros médicos que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017.

## Ficha técnica

- **Capa original:** `GobMunicipal:red_salud_municipal_sc`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.red_salud_municipal_sc`](https://archive.org/details/GobMunicipal.red_salud_municipal_sc)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.red_salud_municipal_sc) (`https://archive.org/details/GobMunicipal.red_salud_municipal_sc`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
