---
type: "Dataset"
title: "Centros Infantiles Municipales"
description: "Capa vectorial sit:centrosinfantiles de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/metadata.json"
    title: "Metadatos de sit:centrosinfantiles en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Infantiles Municipales"
    alt_label:
      - "sit:centrosinfantiles"
      - "geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7530
      sha256: "6a41f6ad02c1566beb82579d341f8a9ea685ff03c236510827e3056390b06f0b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15732
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21153
      sha256: "ddf6ccc9018a774e46e646b49e695b286051f25aa942537e501994cf26c46a9f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169635, -16.549157, -68.047658, -16.450506]
---

# Centros Infantiles Municipales

Capa vectorial sit:centrosinfantiles de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:centrosinfantiles`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-68.169635, -16.549157, -68.047658, -16.450506]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosinfantiles`).
[^metadata]: Metadatos de sit:centrosinfantiles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosinfantiles/datapackage.json`).
