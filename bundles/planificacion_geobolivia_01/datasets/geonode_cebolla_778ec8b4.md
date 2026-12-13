---
type: "Dataset"
title: "Cebolla"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/metadata.json"
    title: "Metadatos de geonode:cebolla_778ec8b4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cebolla"
    alt_label:
      - "geonode:cebolla_778ec8b4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2284007
      sha256: "729f361033907a4a7e2b10ed62a4634e20b6e67376c57b2300f82877470affd5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5865195
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 449496
      sha256: "4e6b4816299a8f26d5024a7aeafd5a2051bff465349745fd75577ce64dd00b73"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.34134, -22.565479, -62.260877, -15.276734]
---

# Cebolla

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:cebolla_778ec8b4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.34134, -22.565479, -62.260877, -15.276734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cebolla_778ec8b4`).
[^metadata]: Metadatos de geonode:cebolla_778ec8b4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cebolla_778ec8b4/datapackage.json`).
