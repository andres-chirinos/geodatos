---
type: "Dataset"
title: "Red de Cañerias de Agua Potable"
description: "Capa vectorial lapaz:red_agua de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/metadata.json"
    title: "Metadatos de lapaz:red_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Cañerias de Agua Potable"
    alt_label:
      - "lapaz:red_agua"
      - "geodatosbolivia_lapaz_sit_lapaz_red_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 599663
      sha256: "345151e80f6cdbfa8876acad5e2556a6ff139c0ca00129e9920706a6c5ef70da"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2230536
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 181407
      sha256: "ef9a223053d7bdaea707667c4ede9dd843e4aab971109fcc339b3eddab60d18e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17265, -16.570835, -68.030058, -16.44012]
---

# Red de Cañerias de Agua Potable

Capa vectorial lapaz:red_agua de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:red_agua`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_red_agua`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_agua)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.17265, -16.570835, -68.030058, -16.44012]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_agua) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_agua`).
[^metadata]: Metadatos de lapaz:red_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_agua/datapackage.json`).
