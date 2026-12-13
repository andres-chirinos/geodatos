---
type: "Dataset"
title: "Focos ap 0206 1009"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/metadata.json"
    title: "Metadatos de geonode:focos_ap_0206_1009_e38e338f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos ap 0206 1009"
    alt_label:
      - "geonode:focos_ap_0206_1009_e38e338f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42240
      sha256: "88911944e187b7c6e11c253571193d330a3e9da0fda4b898df0a419aef350703"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 283212
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50875
      sha256: "fb259f9a8c0575e484305514c925ec67504aba62057a2af5dce5b159994876c3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06444, -21.98357, -57.93213, -9.84922]
---

# Focos ap 0206 1009

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_ap_0206_1009_e38e338f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 627
- **Extensión WGS84:** `[-69.06444, -21.98357, -57.93213, -9.84922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1009_e38e338f`).
[^metadata]: Metadatos de geonode:focos_ap_0206_1009_e38e338f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1009_e38e338f/datapackage.json`).
