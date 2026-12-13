---
type: "Dataset"
title: "Conexiones Físicas Binacionales Sudamérica COSIPLAN (2015)"
description: "Puntos que representan la ubicación geográfica de conexiones físicas binacionales (puentes, túneles)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/metadata.json"
    title: "Metadatos de geonode:conexiones_4fdd043c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Conexiones Físicas Binacionales Sudamérica COSIPLAN (2015)"
    alt_label:
      - "geonode:conexiones_4fdd043c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7049
      sha256: "07dec35f346e02b2916c4a55e176e2d6b61411b613b31391e38328ed00c7207b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14299
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23653
      sha256: "e39161ca30b01aba631be78fa673250453ffbf8abc69bd5231c31bf7369102fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.462498, -33.747174, -51.799697, 8.365589]
---

# Conexiones Físicas Binacionales Sudamérica COSIPLAN (2015)

Puntos que representan la ubicación geográfica de conexiones físicas binacionales (puentes, túneles).

## Ficha técnica

- **Capa original:** `geonode:conexiones_4fdd043c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-72.462498, -33.747174, -51.799697, 8.365589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_conexiones_4fdd043c`).
[^metadata]: Metadatos de geonode:conexiones_4fdd043c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_conexiones_4fdd043c/datapackage.json`).
