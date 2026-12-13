---
type: "Dataset"
title: "Camino"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/metadata.json"
    title: "Metadatos de geonode:camino_6bed119b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Camino"
    alt_label:
      - "geonode:camino_6bed119b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 303786
      sha256: "eed45d9dcc2213e53892060de8a6b3acb45268a9aaafc37ccd1f4dc219d1a6a3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 780050
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 158123
      sha256: "81d56450fc57fa17915bd015afda5c595ad54c8c2338d7ff262866d99d459bde"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.228827, -21.643176, -62.177555, -17.962761]
---

# Camino

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:camino_6bed119b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 808
- **Extensión WGS84:** `[-66.228827, -21.643176, -62.177555, -17.962761]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camino_6bed119b`).
[^metadata]: Metadatos de geonode:camino_6bed119b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_6bed119b/datapackage.json`).
