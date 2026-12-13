---
type: "Dataset"
title: "Canahua"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/metadata.json"
    title: "Metadatos de geonode:canahua_b49fc297 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Canahua"
    alt_label:
      - "geonode:canahua_b49fc297"
      - "geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118477
      sha256: "832afeaa8c218eb6a6a4f52d04d999dacc85cef1c9dca9a9317d119315136544"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 306094
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45857
      sha256: "8ddfc890aa64803fceb9a5fbc1d8ce37d32758cfcd21af41d744515eba39b93d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.789477, -18.277799, -66.395602, -16.008026]
---

# Canahua

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:canahua_b49fc297`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.789477, -18.277799, -66.395602, -16.008026]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_canahua_b49fc297`).
[^metadata]: Metadatos de geonode:canahua_b49fc297 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canahua_b49fc297/datapackage.json`).
