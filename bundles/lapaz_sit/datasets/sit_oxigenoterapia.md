---
type: "Dataset"
title: "oxigenoterapia"
description: "Capa vectorial sit:oxigenoterapia de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_oxigenoterapia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_oxigenoterapia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/metadata.json"
    title: "Metadatos de sit:oxigenoterapia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oxigenoterapia"
    alt_label:
      - "sit:oxigenoterapia"
      - "geodatosbolivia_lapaz_sit_sit_oxigenoterapia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_oxigenoterapia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3224
      sha256: "2a734f48930e49549dd97148db04e611b44703b2bdf8fc5ab51c172f4eda2c7e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_oxigenoterapia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4339
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_oxigenoterapia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19044
      sha256: "51a9816db694638b10521c9df30a4fbb1ecf3fd28d26b6b0f5fd327526effaa7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.156021, -16.538715, -68.047485, -16.475313]
---

# oxigenoterapia

Capa vectorial sit:oxigenoterapia de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:oxigenoterapia`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_oxigenoterapia`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_oxigenoterapia)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-68.156021, -16.538715, -68.047485, -16.475313]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_oxigenoterapia) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_oxigenoterapia`).
[^metadata]: Metadatos de sit:oxigenoterapia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_oxigenoterapia/datapackage.json`).
