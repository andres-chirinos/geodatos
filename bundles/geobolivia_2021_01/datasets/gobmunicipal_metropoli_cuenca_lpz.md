---
type: "Dataset"
title: "Cuencas Hidrográficas de la Región Metropolitana de La Paz, 2017"
description: "Muestra las cuencas hidrográficas de la Región Metropolitana del Departamento de La Paz que corresponde a la Cuenca fluvial del Amazonas y a la Cuenca cerrada del Altiplano. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.metropoli_cuenca_lpz"
    title: "Ítem archivado en Archive.org (GobMunicipal.metropoli_cuenca_lpz)"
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
      es: "Cuencas Hidrográficas de la Región Metropolitana de La Paz, 2017"
    alt_label:
      - "GobMunicipal:metropoli_cuenca_lpz"
      - "GobMunicipal.metropoli_cuenca_lpz"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.metropoli_cuenca_lpz/GobMunicipal:metropoli_cuenca_lpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 785751
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuencas Hidrográficas de la Región Metropolitana de La Paz, 2017

Muestra las cuencas hidrográficas de la Región Metropolitana del Departamento de La Paz que corresponde a la Cuenca fluvial del Amazonas y a la Cuenca cerrada del Altiplano. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz.

## Ficha técnica

- **Capa original:** `GobMunicipal:metropoli_cuenca_lpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.metropoli_cuenca_lpz`](https://archive.org/details/GobMunicipal.metropoli_cuenca_lpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.metropoli_cuenca_lpz) (`https://archive.org/details/GobMunicipal.metropoli_cuenca_lpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
