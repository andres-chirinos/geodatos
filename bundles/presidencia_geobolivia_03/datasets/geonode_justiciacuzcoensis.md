---
type: "Dataset"
title: "justiciacuzcoensis"
description: "Capa vectorial geonode:justiciacuzcoensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/metadata.json"
    title: "Metadatos de geonode:justiciacuzcoensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciacuzcoensis"
    alt_label:
      - "geonode:justiciacuzcoensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4391
      sha256: "de507d515b2e6f7736c91f32b7a0428686ac756643411022de3c47e75124d0ef"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31772
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21787
      sha256: "e14fbf6b6f2c47f4d4a1ff5963f7ed4cc97e3547873a21d420f797d46a46af65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.599994, -11.466664, -68.974994, -10.599997]
---

# justiciacuzcoensis

Capa vectorial geonode:justiciacuzcoensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciacuzcoensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-70.599994, -11.466664, -68.974994, -10.599997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciacuzcoensis`).
[^metadata]: Metadatos de geonode:justiciacuzcoensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciacuzcoensis/datapackage.json`).
