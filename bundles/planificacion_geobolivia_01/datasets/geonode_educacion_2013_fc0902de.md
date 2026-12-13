---
type: "Dataset"
title: "Educación (2013)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/metadata.json"
    title: "Metadatos de geonode:educacion_2013_fc0902de en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Educación (2013)"
    alt_label:
      - "geonode:educacion_2013_fc0902de"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1144729
      sha256: "72cccd336b69d07bb3ef0d3ec13879e6613b67b5f648bc66e5d41c0193077485"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11979005
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 288978
      sha256: "ca0cfa299c899fd5111a8cfd5dd58a9b74ddbb41f6389f97956958f5325dc0ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564775, -22.851828, -57.705089, -10.002658]
---

# Educación (2013)

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:educacion_2013_fc0902de`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15615
- **Extensión WGS84:** `[-69.564775, -22.851828, -57.705089, -10.002658]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_2013_fc0902de`).
[^metadata]: Metadatos de geonode:educacion_2013_fc0902de en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_2013_fc0902de/datapackage.json`).
