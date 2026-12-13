---
type: "Dataset"
title: "Medios de Comunicacion"
description: "Capa vectorial sit:medioscomunicacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/metadata.json"
    title: "Metadatos de sit:medioscomunicacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Medios de Comunicacion"
    alt_label:
      - "sit:medioscomunicacion"
      - "geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8538
      sha256: "044341a0a1219046217042b457e3e682d04cc1664929f61033c52e7b670a3ec7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24241
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19862
      sha256: "5d28bdb23c9d51d3fbdf1091f3ab91df34c82cd895252dd5ca00041aabaf60e3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.13754, -16.548492, -68.068232, -16.492626]
---

# Medios de Comunicacion

Capa vectorial sit:medioscomunicacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:medioscomunicacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.13754, -16.548492, -68.068232, -16.492626]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_medioscomunicacion`).
[^metadata]: Metadatos de sit:medioscomunicacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_medioscomunicacion/datapackage.json`).
