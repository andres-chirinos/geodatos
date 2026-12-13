---
type: "Dataset"
title: "Riesgo helada huarina"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/metadata.json"
    title: "Metadatos de geonode:riesgo_helada_huarina_5cd5b6a5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo helada huarina"
    alt_label:
      - "geonode:riesgo_helada_huarina_5cd5b6a5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60957
      sha256: "af2fba13b48a51cfa2072ac04e0cf5c6b97522a08dc01c459c5ddbba3b2df382"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 224976
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 74180
      sha256: "48a885551051c0f7e2fb3aefff640d26a9763a1585010c7b72e8b98def44b3e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.700682, -16.254471, -68.509333, -16.082088]
---

# Riesgo helada huarina

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_helada_huarina_5cd5b6a5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.700682, -16.254471, -68.509333, -16.082088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_huarina_5cd5b6a5`).
[^metadata]: Metadatos de geonode:riesgo_helada_huarina_5cd5b6a5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_huarina_5cd5b6a5/datapackage.json`).
