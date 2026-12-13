---
type: "Dataset"
title: "bio_areas_deracui_per"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/metadata.json"
    title: "Metadatos de geonode:bio_areas_deracui_per en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bio_areas_deracui_per"
    alt_label:
      - "geonode:bio_areas_deracui_per"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42445
      sha256: "01c22fbab431c68b7854e9a601a4815b95f4488085e4c26b8318b34144f6726b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 204443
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.949887, -16.295921, -68.863439, -15.236435]
---

# bio_areas_deracui_per

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:bio_areas_deracui_per`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 324
- **Extensión WGS84:** `[-69.949887, -16.295921, -68.863439, -15.236435]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_areas_deracui_per`).
[^metadata]: Metadatos de geonode:bio_areas_deracui_per en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_areas_deracui_per/datapackage.json`).
