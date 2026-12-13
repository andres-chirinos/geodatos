---
type: "Dataset"
title: "Zonificacion de áreas con inestabilidad de pendientes en Bolivia (2012)"
description: "Información geoespacial de las áreas de inestabilidad de las pendientes en seis categorías desde muy baja, moderada hasta muy alta, representando la pendiente topográfica y la altura de las laderas que son factores que condicionan el desarrollo de procesos de deslizamiento por su contribución a la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/metadata.json"
    title: "Metadatos de geonode:amenazadedeslizamiento_9a9d22d1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonificacion de áreas con inestabilidad de pendientes en Bolivia (2012)"
    alt_label:
      - "geonode:amenazadedeslizamiento_9a9d22d1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1156385
      sha256: "83b129a4b79eac5fe52c493fd87189b3f78b1586ab56f46d26093c7eed549617"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3867029
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 576696
      sha256: "cca9fb1763f172a015afc228efcfb80a824aba11b27c3f1af11b1239d72d8125"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.631574, -22.902755, -57.477354, -9.657111]
---

# Zonificacion de áreas con inestabilidad de pendientes en Bolivia (2012)

Información geoespacial de las áreas de inestabilidad de las pendientes en seis categorías desde muy baja, moderada hasta muy alta, representando la pendiente topográfica y la altura de las laderas que son factores que condicionan el desarrollo de procesos de deslizamiento por su contribución a la inestabilidad de los materiales; tanto es así que son parámetros utilizados sistemáticamente en la mayoría de los métodos de cálculo de estabilidad de taludes. Elaborado por el Ministerio de Planificación del Desarrollo en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:amenazadedeslizamiento_9a9d22d1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-69.631574, -22.902755, -57.477354, -9.657111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenazadedeslizamiento_9a9d22d1`).
[^metadata]: Metadatos de geonode:amenazadedeslizamiento_9a9d22d1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenazadedeslizamiento_9a9d22d1/datapackage.json`).
