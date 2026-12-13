---
type: "Dataset"
title: "Passiflorainsignis"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/metadata.json"
    title: "Metadatos de geonode:passiflorainsignis_f9d278fe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Passiflorainsignis"
    alt_label:
      - "geonode:passiflorainsignis_f9d278fe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4692
      sha256: "ffae8b6385fff36de7129f79c74c478b8a51780f465a0e4f9e4d6564228f030e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49099
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23034
      sha256: "3f0ba38bfa19ac22aa3b27a9421f1dbc603625f59875326fbb61d49f50309d0a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.716661, -16.491664, -67.633327, -15.616664]
---

# Passiflorainsignis

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:passiflorainsignis_f9d278fe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-68.716661, -16.491664, -67.633327, -15.616664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passiflorainsignis_f9d278fe`).
[^metadata]: Metadatos de geonode:passiflorainsignis_f9d278fe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorainsignis_f9d278fe/datapackage.json`).
