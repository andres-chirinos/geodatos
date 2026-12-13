---
type: "Dataset"
title: "Parques, plazas y áreas verdes del Municipio Santa Cruz de la Sierra 2017"
description: "Localiza los parques, plazas y áreas verdes que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, son lugares de recreación y esparcimiento para toda la ciudadanía, información obtenida de la pagina web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 201…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.plazas_sc"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.plazas_sc)"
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
      es: "Parques, plazas y áreas verdes del Municipio Santa Cruz de la Sierra 2017"
    alt_label:
      - "GobMunicipal:plazas_sc"
      - "geobolivia_GobMunicipal.plazas_sc"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.plazas_sc/GobMunicipal:plazas_sc.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8995
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Parques, plazas y áreas verdes del Municipio Santa Cruz de la Sierra 2017

Localiza los parques, plazas y áreas verdes que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, son lugares de recreación y esparcimiento para toda la ciudadanía, información obtenida de la pagina web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017.

## Ficha técnica

- **Capa original:** `GobMunicipal:plazas_sc`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.plazas_sc`](https://archive.org/details/geobolivia_GobMunicipal.plazas_sc)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.plazas_sc) (`https://archive.org/details/geobolivia_GobMunicipal.plazas_sc`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
