---
type: "Dataset"
title: "Mapa de comunidades que hablan Mojeño, 2001"
description: "Población hablante, por comunidad, capaz de expresarse en Mojeño (datos del Censo Nacional de Población y Vivienda 2001)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_universidades.id_mojeno"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.id_mojeno)"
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
      es: "Mapa de comunidades que hablan Mojeño, 2001"
    alt_label:
      - "universidades:id_mojeno"
      - "geobolivia_universidades.id_mojeno"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.id_mojeno/universidades:id_mojeno.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28602649
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de comunidades que hablan Mojeño, 2001

Población hablante, por comunidad, capaz de expresarse en Mojeño (datos del Censo Nacional de Población y Vivienda 2001)

## Ficha técnica

- **Capa original:** `universidades:id_mojeno`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.id_mojeno`](https://archive.org/details/geobolivia_universidades.id_mojeno)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.id_mojeno) (`https://archive.org/details/geobolivia_universidades.id_mojeno`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
