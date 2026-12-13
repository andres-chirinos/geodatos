---
type: "Dataset"
title: "Cuerpos de agua en Bolivia"
description: "Información geoespacial de la ubicación y extensión sobre los cuerpos de agua en el territorio de Bolivia, para así conocer la importancia en cuanto a los recursos hídricos que existen en nuestro país para poder tener conocimiento sobre los cuerpos de agua y poder tener reservorios para la demanda…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/metadata.json"
    title: "Metadatos de geonode:cuerpos_agua_9633734a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuerpos de agua en Bolivia"
    alt_label:
      - "geonode:cuerpos_agua_9633734a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1319803
      sha256: "73c9c7a98e81bee2d537fbc5a10b03c8b14b49b92405a4d4bda975cff6205e0d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2998615
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 337371
      sha256: "95d723198f3503973a2395a6ab2569192af65943bcbf67aee7a5f2d5f5daafcb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034967, -22.873441, -57.517526, -9.664261]
---

# Cuerpos de agua en Bolivia

Información geoespacial de la ubicación y extensión sobre los cuerpos de agua en el territorio de Bolivia, para así conocer la importancia en cuanto a los recursos hídricos que existen en nuestro país para poder tener conocimiento sobre los cuerpos de agua y poder tener reservorios para la demanda cresiente que existe por este vital recurso

## Ficha técnica

- **Capa original:** `geonode:cuerpos_agua_9633734a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1088
- **Extensión WGS84:** `[-70.034967, -22.873441, -57.517526, -9.664261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuerpos_agua_9633734a`).
[^metadata]: Metadatos de geonode:cuerpos_agua_9633734a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuerpos_agua_9633734a/datapackage.json`).
