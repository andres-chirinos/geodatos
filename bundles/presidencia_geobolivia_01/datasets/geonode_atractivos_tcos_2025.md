---
type: "Dataset"
title: "atractivos_tcos_2025"
description: "Capa vectorial geonode:atractivos_tcos_2025 de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/metadata.json"
    title: "Metadatos de geonode:atractivos_tcos_2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "atractivos_tcos_2025"
    alt_label:
      - "geonode:atractivos_tcos_2025"
      - "geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51020
      sha256: "c1ad017a42d5accfa14272dc2bb60525d44da6b70331e49f10933ddf43400de2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 335454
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.429, -22.8, -58.081, -9.888]
---

# atractivos_tcos_2025

Capa vectorial geonode:atractivos_tcos_2025 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:atractivos_tcos_2025`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 420
- **Extensión WGS84:** `[-69.429, -22.8, -58.081, -9.888]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_tcos_2025`).
[^metadata]: Metadatos de geonode:atractivos_tcos_2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_tcos_2025/datapackage.json`).
