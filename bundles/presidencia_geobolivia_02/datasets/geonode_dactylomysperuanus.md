---
type: "Dataset"
title: "dactylomysperuanus"
description: "Capa vectorial geonode:dactylomysperuanus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/metadata.json"
    title: "Metadatos de geonode:dactylomysperuanus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "dactylomysperuanus"
    alt_label:
      - "geonode:dactylomysperuanus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 207208
      sha256: "5fcdbe734495b19a80617cf522547f03d597dd3b0ba1b6a7d0d5012b09ac7e5d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5690084
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 254396
      sha256: "1ef9f12e6b218f804ed94e21803120488bb2473dc1e32f4da3a80f50d85becad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-74.208328, -19.799998, -63.491661, -11.141664]
---

# dactylomysperuanus

Capa vectorial geonode:dactylomysperuanus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:dactylomysperuanus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8288
- **Extensión WGS84:** `[-74.208328, -19.799998, -63.491661, -11.141664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dactylomysperuanus`).
[^metadata]: Metadatos de geonode:dactylomysperuanus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dactylomysperuanus/datapackage.json`).
