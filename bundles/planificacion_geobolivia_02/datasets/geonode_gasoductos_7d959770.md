---
type: "Dataset"
title: "Gasoductos"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/metadata.json"
    title: "Metadatos de geonode:gasoductos_7d959770 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gasoductos"
    alt_label:
      - "geonode:gasoductos_7d959770"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11939
      sha256: "43fed098b772965e8ec3170fa54a61d70bd0bf712878e5a6ecec1462e766a4b8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19639
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33983
      sha256: "724627a95552ab05f79cea20b71f71cc939a569f3d207624ab871b9e3f71725f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.731529, -21.992499, -63.174391, -20.382274]
---

# Gasoductos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:gasoductos_7d959770`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-64.731529, -21.992499, -63.174391, -20.382274]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gasoductos_7d959770`).
[^metadata]: Metadatos de geonode:gasoductos_7d959770 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasoductos_7d959770/datapackage.json`).
