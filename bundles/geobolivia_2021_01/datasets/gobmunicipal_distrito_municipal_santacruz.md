---
type: "Dataset"
title: "Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia"
description: "Muestra los límites referenciales de los distritos municipales de Santa Cruz de la Sierra del departamento de Santa Cruz, se observa los 16 distritos urbanos y rurales."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.distrito_municipal_santacruz"
    title: "Ítem archivado en Archive.org (GobMunicipal.distrito_municipal_santacruz)"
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
      es: "Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia"
    alt_label:
      - "GobMunicipal:distrito_municipal_santacruz"
      - "GobMunicipal.distrito_municipal_santacruz"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.distrito_municipal_santacruz/GobMunicipal:distrito_municipal_santacruz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50649
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia

Muestra los límites referenciales de los distritos municipales de Santa Cruz de la Sierra del departamento de Santa Cruz, se observa los 16 distritos urbanos y rurales.

## Ficha técnica

- **Capa original:** `GobMunicipal:distrito_municipal_santacruz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.distrito_municipal_santacruz`](https://archive.org/details/GobMunicipal.distrito_municipal_santacruz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.distrito_municipal_santacruz) (`https://archive.org/details/GobMunicipal.distrito_municipal_santacruz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
