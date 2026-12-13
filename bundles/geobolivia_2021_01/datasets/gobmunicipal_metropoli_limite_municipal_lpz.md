---
type: "Dataset"
title: "Municipios que conforman la Región Metropolitana de La Paz, Bolivia 2017"
description: "Identifican los 8 municipios que conforman la Región Metropolitana del Departamento de La Paz: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.metropoli_limite_municipal_lpz"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_limite_municipal_lpz)"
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
      es: "Municipios que conforman la Región Metropolitana de La Paz, Bolivia 2017"
    alt_label:
      - "GobMunicipal:metropoli_limite_municipal_lpz"
      - "geobolivia_GobMunicipal.metropoli_limite_municipal_lpz"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.metropoli_limite_municipal_lpz/GobMunicipal:metropoli_limite_municipal_lpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 270364
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios que conforman la Región Metropolitana de La Paz, Bolivia 2017

Identifican los 8 municipios que conforman la Región Metropolitana del Departamento de La Paz: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz.  Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `GobMunicipal:metropoli_limite_municipal_lpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.metropoli_limite_municipal_lpz`](https://archive.org/details/geobolivia_GobMunicipal.metropoli_limite_municipal_lpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_limite_municipal_lpz) (`https://archive.org/details/geobolivia_GobMunicipal.metropoli_limite_municipal_lpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
