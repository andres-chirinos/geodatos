---
type: "Dataset"
title: "Red de Energia Electrica"
description: "Capa vectorial lapaz:red_electrica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_electrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_electrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/metadata.json"
    title: "Metadatos de lapaz:red_electrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Energia Electrica"
    alt_label:
      - "lapaz:red_electrica"
      - "geodatosbolivia_lapaz_sit_lapaz_red_electrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_electrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 196754
      sha256: "6880ce5ed6afed4a96807e657aaa78497905ac1563cb0c9c43e9f099dbb6f2cb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_electrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1288393
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_electrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 152952
      sha256: "313230064d80676affebf82764343787c5102574140bd2c3a9629ef5b4994d74"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167702, -16.569832, -68.035343, -16.44117]
---

# Red de Energia Electrica

Capa vectorial lapaz:red_electrica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:red_electrica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_red_electrica`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_electrica)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.167702, -16.569832, -68.035343, -16.44117]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_electrica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_electrica`).
[^metadata]: Metadatos de lapaz:red_electrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_electrica/datapackage.json`).
