---
type: "Dataset"
title: "Apeaderos (Paradas) de la Linea Roja y Verde del Tren Metropolitano de Cochabamba"
description: "Apeaderos (Paradas) de la Liena Roja y Verde del Tren Metropolitano de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/metadata.json"
    title: "Metadatos de geonode:em_apeaderos_lr_lv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Apeaderos (Paradas) de la Linea Roja y Verde del Tren Metropolitano de Cochabamba"
    alt_label:
      - "geonode:em_apeaderos_lr_lv"
      - "geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5645
      sha256: "6449beaed8f157cfd39dcc10c68a351c2d71a4be15478cd5108d8924be459b23"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11657
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23919
      sha256: "8e5bda4b8de7db66911583a948e780c308813e0c5c145a5475bba3155c96653e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.331492, -17.473113, -66.118479, -17.398642]
---

# Apeaderos (Paradas) de la Linea Roja y Verde del Tren Metropolitano de Cochabamba

Apeaderos (Paradas) de la Liena Roja y Verde del Tren Metropolitano de Cochabamba

## Ficha técnica

- **Capa original:** `geonode:em_apeaderos_lr_lv`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-66.331492, -17.473113, -66.118479, -17.398642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_em_apeaderos_lr_lv`).
[^metadata]: Metadatos de geonode:em_apeaderos_lr_lv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_em_apeaderos_lr_lv/datapackage.json`).
