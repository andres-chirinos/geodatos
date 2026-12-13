---
type: "Dataset"
title: "Atractivos Turisticos de Bolivia 2024"
description: "Distribución de atractivos, sitios turisticos, detallando su vocación, temoralidades, limitaciones, tipo de tranporte, alimentación, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/metadata.json"
    title: "Metadatos de geonode:completo_atractivos_tcos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Atractivos Turisticos de Bolivia 2024"
    alt_label:
      - "geonode:completo_atractivos_tcos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76597
      sha256: "9217da809065e7d4b8f80acae387e6295e4c16293dd9e824fae9e2d050419482"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 491122
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44455
      sha256: "68312b09775c9e625ec8d352d24dd51a3dcc01ec6b0f2ca3262c22a60224081a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.429, -22.833, -57.756, -9.888]
---

# Atractivos Turisticos de Bolivia 2024

Distribución de atractivos, sitios turisticos, detallando su vocación, temoralidades, limitaciones, tipo de tranporte, alimentación, etc.

## Ficha técnica

- **Capa original:** `geonode:completo_atractivos_tcos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 474
- **Extensión WGS84:** `[-69.429, -22.833, -57.756, -9.888]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_completo_atractivos_tcos`).
[^metadata]: Metadatos de geonode:completo_atractivos_tcos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_completo_atractivos_tcos/datapackage.json`).
