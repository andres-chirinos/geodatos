---
type: "Dataset"
title: "Espejo de Agua del Lago Uru Uru 24-02-2025"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/metadata.json"
    title: "Metadatos de geonode:luu_24022025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Espejo de Agua del Lago Uru Uru 24-02-2025"
    alt_label:
      - "geonode:luu_24022025"
      - "geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4455097
      sha256: "7dc325360b19606a28b6d7df42f179fe9492f9365e50d3780f482d2671fde5ca"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12192805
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.203379, -18.196367, -67.034809, -18.012236]
---

# Espejo de Agua del Lago Uru Uru 24-02-2025

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:luu_24022025`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.203379, -18.196367, -67.034809, -18.012236]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_luu_24022025`).
[^metadata]: Metadatos de geonode:luu_24022025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_24022025/datapackage.json`).
