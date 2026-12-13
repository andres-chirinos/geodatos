---
type: "Dataset"
title: "Red hidrográfica metropolitana de cuarto orden"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/metadata.json"
    title: "Metadatos de geonode:layer_4toorden_met_416b875d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red hidrográfica metropolitana de cuarto orden"
    alt_label:
      - "geonode:layer_4toorden_met_416b875d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12026
      sha256: "967164ad12a4fb6423acbe2ff2026ca80fd4f72f0b6fac562a5b5a30580b98e7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43065
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31890
      sha256: "294bf3166f76d6b324002d1cfedf56a11d3cb3b9db053451b936aa773b72e51c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2417, -21.8556, -61.4167, -15.1953]
---

# Red hidrográfica metropolitana de cuarto orden

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_4toorden_met_416b875d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 103
- **Extensión WGS84:** `[-69.2417, -21.8556, -61.4167, -15.1953]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_met_416b875d`).
[^metadata]: Metadatos de geonode:layer_4toorden_met_416b875d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_met_416b875d/datapackage.json`).
