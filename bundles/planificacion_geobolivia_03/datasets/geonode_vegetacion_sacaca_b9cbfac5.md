---
type: "Dataset"
title: "Vegetacion sacaca"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/metadata.json"
    title: "Metadatos de geonode:vegetacion_sacaca_b9cbfac5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vegetacion sacaca"
    alt_label:
      - "geonode:vegetacion_sacaca_b9cbfac5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45270
      sha256: "92e6052491bee437bdf46ebe26651fde92604907647c52d5a14de8b5d8c08774"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126390
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82519
      sha256: "916e6bd6daabfadb085cf75bb4d91fe1afe4ec2c95cb89cc0071a00e5ec1a4f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.531121, -18.389009, -66.182816, -17.947292]
---

# Vegetacion sacaca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vegetacion_sacaca_b9cbfac5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.531121, -18.389009, -66.182816, -17.947292]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_sacaca_b9cbfac5`).
[^metadata]: Metadatos de geonode:vegetacion_sacaca_b9cbfac5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_sacaca_b9cbfac5/datapackage.json`).
