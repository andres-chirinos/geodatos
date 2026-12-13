---
type: "Dataset"
title: "Hospedajes, 2025 [TD]"
description: "Información geoespacial sobre la ubicación y características de hospedaje en diferentes ciudades y departamentos de Bolivia. Incluye datos relacionados con el nombre y tipo de hospedaje que posee. La información proviene del Viceministerio de Turismo (VICE-TURISMO)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/metadata.json"
    title: "Metadatos de geonode:hospedaje_27822c55 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hospedajes, 2025 [TD]"
    alt_label:
      - "geonode:hospedaje_27822c55"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9469
      sha256: "58f13821bfeec94900b209e8cce68797091281d30df34f571a380eb1156d3499"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28571
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22591
      sha256: "a94d466cef66856c086b264ea4550bdb93c1ddc4d3dcd3e94a1ed58c8e5e5a38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.071, -21.944, -58.149, -11.018]
---

# Hospedajes, 2025 [TD]

Información geoespacial sobre la ubicación y características de hospedaje en diferentes ciudades y departamentos de Bolivia. Incluye datos relacionados con el nombre y tipo de hospedaje que posee. La información proviene del Viceministerio de Turismo (VICE-TURISMO).

## Ficha técnica

- **Capa original:** `geonode:hospedaje_27822c55`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.071, -21.944, -58.149, -11.018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospedaje_27822c55`).
[^metadata]: Metadatos de geonode:hospedaje_27822c55 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedaje_27822c55/datapackage.json`).
