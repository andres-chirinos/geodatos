---
type: "Dataset"
title: "Actualizacion Manzanos Censo 2022"
description: "Capa vectorial sit:actualizacionmanzanos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/metadata.json"
    title: "Metadatos de sit:actualizacionmanzanos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actualizacion Manzanos Censo 2022"
    alt_label:
      - "sit:actualizacionmanzanos"
      - "geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9823420
      sha256: "d7cfd7df7ff22a96623f44beb7c9457a825e3b8d5348a805b5cf71d43a8ebe61"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42359925
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1394840
      sha256: "e666c0b20db6215407ae02dd4b1cbf601ce9ee219ce6e58077305a9d86aaf5d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171599, -16.616606, -67.641684, -15.510232]
---

# Actualizacion Manzanos Censo 2022

Capa vectorial sit:actualizacionmanzanos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:actualizacionmanzanos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 14192
- **Extensión WGS84:** `[-68.171599, -16.616606, -67.641684, -15.510232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_actualizacionmanzanos`).
[^metadata]: Metadatos de sit:actualizacionmanzanos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actualizacionmanzanos/datapackage.json`).
