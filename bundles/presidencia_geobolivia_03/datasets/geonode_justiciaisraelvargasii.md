---
type: "Dataset"
title: "justiciaisraelvargasii"
description: "Capa vectorial geonode:justiciaisraelvargasii de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/metadata.json"
    title: "Metadatos de geonode:justiciaisraelvargasii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciaisraelvargasii"
    alt_label:
      - "geonode:justiciaisraelvargasii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29085
      sha256: "e58ffc38603d1a1b973d8447fc298ef3d2904f710965ee267106274e3352ec98"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 659728
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61374
      sha256: "c72edd903d5656745dbc523385eb27b366694e351f0f11c6e1068eaad58e9e54"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.924994, -15.633331, -63.099994, -14.074998]
---

# justiciaisraelvargasii

Capa vectorial geonode:justiciaisraelvargasii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciaisraelvargasii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1136
- **Extensión WGS84:** `[-63.924994, -15.633331, -63.099994, -14.074998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaisraelvargasii`).
[^metadata]: Metadatos de geonode:justiciaisraelvargasii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaisraelvargasii/datapackage.json`).
