---
type: "Dataset"
title: "Isoyetas30"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/metadata.json"
    title: "Metadatos de geonode:isoyetas30_cc56fb0b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isoyetas30"
    alt_label:
      - "geonode:isoyetas30_cc56fb0b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 172055
      sha256: "97d3bc3765f85e5f112519cfe00f3565b832f18f39e8b9cca8d2e65717ad29d2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 354499
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 122904
      sha256: "69a8c44d96d10d82940718da6669164b79c848bc3e6c6c30e68c6000cdcfafad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56928, -22.600813, -57.620391, -10.468843]
---

# Isoyetas30

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:isoyetas30_cc56fb0b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-69.56928, -22.600813, -57.620391, -10.468843]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas30_cc56fb0b`).
[^metadata]: Metadatos de geonode:isoyetas30_cc56fb0b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas30_cc56fb0b/datapackage.json`).
