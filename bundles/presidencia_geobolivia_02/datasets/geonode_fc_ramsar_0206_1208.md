---
type: "Dataset"
title: "fc_ramsar_0206_1208"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/metadata.json"
    title: "Metadatos de geonode:fc_ramsar_0206_1208 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fc_ramsar_0206_1208"
    alt_label:
      - "geonode:fc_ramsar_0206_1208"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12453
      sha256: "44fa9e28804efc06d599612ff84b2fa9fb5bafee4fe26b8f0653c0f791c597de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51216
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11569, -21.90932, -57.73134, -10.84366]
---

# fc_ramsar_0206_1208

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:fc_ramsar_0206_1208`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 120
- **Extensión WGS84:** `[-69.11569, -21.90932, -57.73134, -10.84366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fc_ramsar_0206_1208`).
[^metadata]: Metadatos de geonode:fc_ramsar_0206_1208 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_ramsar_0206_1208/datapackage.json`).
