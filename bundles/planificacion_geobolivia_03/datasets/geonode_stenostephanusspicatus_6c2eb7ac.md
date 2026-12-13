---
type: "Dataset"
title: "Stenostephanusspicatus"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/metadata.json"
    title: "Metadatos de geonode:stenostephanusspicatus_6c2eb7ac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Stenostephanusspicatus"
    alt_label:
      - "geonode:stenostephanusspicatus_6c2eb7ac"
      - "geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3815
      sha256: "03f206a454dff6a87758039dce8d7bd2dd830b6a40eb42ca18ce553b0d496792"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27123
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24445
      sha256: "f7bbe1a22dd8f5b84fd01022852ad18ab21e4338e13befe8b2db371888895cde"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.766661, -17.208331, -65.449994, -16.816664]
---

# Stenostephanusspicatus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:stenostephanusspicatus_6c2eb7ac`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-65.766661, -17.208331, -65.449994, -16.816664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_stenostephanusspicatus_6c2eb7ac`).
[^metadata]: Metadatos de geonode:stenostephanusspicatus_6c2eb7ac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_stenostephanusspicatus_6c2eb7ac/datapackage.json`).
