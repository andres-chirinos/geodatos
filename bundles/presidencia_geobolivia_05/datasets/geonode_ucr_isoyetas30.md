---
type: "Dataset"
title: "Mapa de presipitación en Bolivia"
description: "El mapa muestra la distribución de presipitaciones a nivel naciolal, fue elaborado por la Unidad de Contingencia Rural del Ministerio de Desarrollo Rural y Tierras"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/metadata.json"
    title: "Metadatos de geonode:ucr_isoyetas30 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de presipitación en Bolivia"
    alt_label:
      - "geonode:ucr_isoyetas30"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179527
      sha256: "8bcfb62cbce414a64a609efff96015b20eebf60db0d911e475c631f4a9c3d9b5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 354391
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123027
      sha256: "253952101320d75a92f18590457e46ab5724d59ee80b63b1a923bdef554a4f3b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56928, -22.600813, -57.620391, -10.468843]
---

# Mapa de presipitación en Bolivia

El mapa muestra la distribución de presipitaciones a nivel naciolal, fue elaborado por la Unidad de Contingencia Rural del Ministerio de Desarrollo Rural y Tierras

## Ficha técnica

- **Capa original:** `geonode:ucr_isoyetas30`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-69.56928, -22.600813, -57.620391, -10.468843]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isoyetas30`).
[^metadata]: Metadatos de geonode:ucr_isoyetas30 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isoyetas30/datapackage.json`).
