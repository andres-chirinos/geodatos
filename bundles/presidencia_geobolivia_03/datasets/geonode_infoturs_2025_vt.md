---
type: "Dataset"
title: "infoturs_2025_vt"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/metadata.json"
    title: "Metadatos de geonode:infoturs_2025_vt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "infoturs_2025_vt"
    alt_label:
      - "geonode:infoturs_2025_vt"
      - "geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9134
      sha256: "8294fbed67f59e7fac4980d5aeaacad212d0d795b1da86e6cf4387a9e4924579"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16542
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.149653, -21.547121, -63.140796, -14.836763]
---

# infoturs_2025_vt

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:infoturs_2025_vt`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-68.149653, -21.547121, -63.140796, -14.836763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_infoturs_2025_vt`).
[^metadata]: Metadatos de geonode:infoturs_2025_vt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infoturs_2025_vt/datapackage.json`).
