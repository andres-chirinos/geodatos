---
type: "Dataset"
title: "Estaciones férreas"
description: "El mapa presenta la ubicación y distribución de las estaciones en una red de ferrocarril en el Estado Plurinacional de Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_ferreas_05nmf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones férreas"
    alt_label:
      - "infospie:layer_estaciones_ferreas_05nmf"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2663
      sha256: "3e626453473a1450c1c9668a32481f0ba08913df7d7267cf1e3ef5ab5d9f99ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2196
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19550
      sha256: "234b17bc1dacd9bac03dc705f90f09b96248294e810f45122dd2d0eb1c687e53"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.109876, -22.083207, -57.714439, -17.792882]
---

# Estaciones férreas

El mapa presenta la ubicación y distribución de las estaciones en una red de ferrocarril en el Estado Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_ferreas_05nmf`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-67.109876, -22.083207, -57.714439, -17.792882]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_ferreas_05nmf`).
[^metadata]: Metadatos de infospie:layer_estaciones_ferreas_05nmf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_ferreas_05nmf/datapackage.json`).
