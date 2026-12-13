---
type: "Dataset"
title: "Red de Alcantarillado"
description: "Capa vectorial lapaz:red_alcantarillado de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/metadata.json"
    title: "Metadatos de lapaz:red_alcantarillado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Alcantarillado"
    alt_label:
      - "lapaz:red_alcantarillado"
      - "geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 195094
      sha256: "846cee586da430a23a65e2475aab0afa56ad83454a3aa495fab6ed3e6d7eb7d9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1282965
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124460
      sha256: "f6f60b9c1d725e14f94eab067904c3d011c3ae02e8c90b0236e3a2258ee97a62"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.172694, -16.569169, -68.032093, -16.445686]
---

# Red de Alcantarillado

Capa vectorial lapaz:red_alcantarillado de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:red_alcantarillado`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.172694, -16.569169, -68.032093, -16.445686]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado`).
[^metadata]: Metadatos de lapaz:red_alcantarillado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado/datapackage.json`).
