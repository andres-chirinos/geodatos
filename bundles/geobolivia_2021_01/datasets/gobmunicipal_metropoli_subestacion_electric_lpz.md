---
type: "Dataset"
title: "Subestaciones Eléctricas de la Región Metropolitana de La Paz, Bolivia 2017"
description: "Muestra la distribución espacial de sub-estaciones eléctricas en la Región Metropolitana del Departamento de La Paz, dato obtenido del Atlas de la Región Metropolitana presentado en agosto 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz)"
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
      es: "Subestaciones Eléctricas de la Región Metropolitana de La Paz, Bolivia 2017"
    alt_label:
      - "GobMunicipal:metropoli_subestacion_electric_lpz"
      - "geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz/GobMunicipal:metropoli_subestacion_electric_lpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17094
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Subestaciones Eléctricas de la Región Metropolitana de La Paz, Bolivia 2017

Muestra la distribución espacial de sub-estaciones eléctricas en la Región Metropolitana del Departamento de La Paz, dato obtenido del Atlas de la Región Metropolitana presentado en agosto 2017.

## Ficha técnica

- **Capa original:** `GobMunicipal:metropoli_subestacion_electric_lpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz`](https://archive.org/details/geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz) (`https://archive.org/details/geobolivia_GobMunicipal.metropoli_subestacion_electric_lpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
