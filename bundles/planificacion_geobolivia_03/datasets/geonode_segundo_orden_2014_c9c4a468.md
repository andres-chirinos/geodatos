---
type: "Dataset"
title: "Segundo orden (2014)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/metadata.json"
    title: "Metadatos de geonode:segundo_orden_2014_c9c4a468 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Segundo orden (2014)"
    alt_label:
      - "geonode:segundo_orden_2014_c9c4a468"
      - "geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52801
      sha256: "7a66a0a49084a561abf0d8cbc1beeac5ad751dec3e89204a884d371de3b98881"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 244736
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46490
      sha256: "95182d6d0cc6775fe2b300340369e9b826d54c12d00085276a123c78b73ed494"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.587131, -22.830987, -58.399307, -10.537513]
---

# Segundo orden (2014)

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:segundo_orden_2014_c9c4a468`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 718
- **Extensión WGS84:** `[-69.587131, -22.830987, -58.399307, -10.537513]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_segundo_orden_2014_c9c4a468`).
[^metadata]: Metadatos de geonode:segundo_orden_2014_c9c4a468 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_segundo_orden_2014_c9c4a468/datapackage.json`).
