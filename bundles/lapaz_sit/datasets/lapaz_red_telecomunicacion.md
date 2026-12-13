---
type: "Dataset"
title: "Red de Telecomunicaciones"
description: "Redes de telecomunicaciones que operan en el Municipio de La Paz, fuente SIREMU."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/metadata.json"
    title: "Metadatos de lapaz:red_telecomunicacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Telecomunicaciones"
    alt_label:
      - "lapaz:red_telecomunicacion"
      - "geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 252063
      sha256: "a2d2608722d8673c277b9e049473d6917b2ebb29c92df182c0ff42c905fbabbe"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1459341
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 141663
      sha256: "e9762297448c3b1c6b3138481e3f9ef32df726053ae581d2af9ca07f9e6bd093"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167656, -16.542438, -68.077439, -16.45123]
---

# Red de Telecomunicaciones

Redes de telecomunicaciones que operan en el Municipio de La Paz, fuente SIREMU.

## Ficha técnica

- **Capa original:** `lapaz:red_telecomunicacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.167656, -16.542438, -68.077439, -16.45123]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_telecomunicacion`).
[^metadata]: Metadatos de lapaz:red_telecomunicacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_telecomunicacion/datapackage.json`).
