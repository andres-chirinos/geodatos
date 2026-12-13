---
type: "Dataset"
title: "Cuadriculas Mineras 2021"
description: "Cuadriculas Mineras, Autoridad Jurisdiccional Administrativa Minera, Dirección de Catastro y Cuadriculado Minero, 2021."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/metadata.json"
    title: "Metadatos de lapaz:cuadriculasmineras2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuadriculas Mineras 2021"
    alt_label:
      - "lapaz:cuadriculasmineras2021"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39637
      sha256: "09bb9643d20cd040993df120b3ff5b9d4fee8dc35b3d0a7518e8b8693e662a85"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116984
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51345
      sha256: "71609f5c830f93bddc98b803cb144c43562ea22738f7ad7e1bfc7e41ebb4befe"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.237867, -16.563732, -67.599077, -15.739682]
---

# Cuadriculas Mineras 2021

Cuadriculas Mineras, Autoridad Jurisdiccional Administrativa Minera, Dirección de Catastro y Cuadriculado Minero, 2021.

## Ficha técnica

- **Capa original:** `lapaz:cuadriculasmineras2021`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 238
- **Extensión WGS84:** `[-68.237867, -16.563732, -67.599077, -15.739682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2021`).
[^metadata]: Metadatos de lapaz:cuadriculasmineras2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2021/datapackage.json`).
