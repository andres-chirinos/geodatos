---
type: "Dataset"
title: "Áreas de Derecho Acuícola en el Lago Titicaca - Perú"
description: "Representa las áreas con derecho acuícola en el lago Titicaca, sector Perú."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/metadata.json"
    title: "Metadatos de geonode:bio_areas_deracui_per_5bac5ed0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de Derecho Acuícola en el Lago Titicaca - Perú"
    alt_label:
      - "geonode:bio_areas_deracui_per_5bac5ed0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43028
      sha256: "35010a675cc10c718ddc8d1fe30513e4935eb0d280d050ef8917a0265d4bc08d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 209195
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35739
      sha256: "fba1c5243302e06afc50552b5f77823c7cf329c61c05ae653408775f98e3b109"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.949887, -16.295921, -68.863439, -15.236435]
---

# Áreas de Derecho Acuícola en el Lago Titicaca - Perú

Representa las áreas con derecho acuícola en el lago Titicaca, sector Perú.

## Ficha técnica

- **Capa original:** `geonode:bio_areas_deracui_per_5bac5ed0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 324
- **Extensión WGS84:** `[-69.949887, -16.295921, -68.863439, -15.236435]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_areas_deracui_per_5bac5ed0`).
[^metadata]: Metadatos de geonode:bio_areas_deracui_per_5bac5ed0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_areas_deracui_per_5bac5ed0/datapackage.json`).
