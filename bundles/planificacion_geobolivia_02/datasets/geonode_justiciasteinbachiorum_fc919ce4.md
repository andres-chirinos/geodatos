---
type: "Dataset"
title: "Justiciasteinbachiorum"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/metadata.json"
    title: "Metadatos de geonode:justiciasteinbachiorum_fc919ce4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Justiciasteinbachiorum"
    alt_label:
      - "geonode:justiciasteinbachiorum_fc919ce4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4674
      sha256: "043f87c02a718a9cf8258c597bb6e2956207cb0863572def3a2c7fe3daf0bc1a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56687
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24486
      sha256: "088e83b453140d8e07a537e6aaf63f28586e1ea3c2eafb1e04c8e72c86c16f37"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.966661, -17.924998, -64.216661, -17.516664]
---

# Justiciasteinbachiorum

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:justiciasteinbachiorum_fc919ce4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-64.966661, -17.924998, -64.216661, -17.516664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciasteinbachiorum_fc919ce4`).
[^metadata]: Metadatos de geonode:justiciasteinbachiorum_fc919ce4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciasteinbachiorum_fc919ce4/datapackage.json`).
