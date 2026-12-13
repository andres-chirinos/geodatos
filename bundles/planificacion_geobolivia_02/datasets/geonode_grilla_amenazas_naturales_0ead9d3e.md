---
type: "Dataset"
title: "Grilla amenazas naturales"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/metadata.json"
    title: "Metadatos de geonode:grilla_amenazas_naturales_0ead9d3e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla amenazas naturales"
    alt_label:
      - "geonode:grilla_amenazas_naturales_0ead9d3e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1716036
      sha256: "61df24437a4f2cd1484e29e2458fbc95ab84ebe49d36fa2e969701abfa1044b3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14030608
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 912648
      sha256: "0ad7bde40f0554fe1daeb7b7e35520934b55c069ed0299386867d7bd26f95605"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.424592, -16.711592, -67.92786, -16.428983]
---

# Grilla amenazas naturales

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:grilla_amenazas_naturales_0ead9d3e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32430
- **Extensión WGS84:** `[-68.424592, -16.711592, -67.92786, -16.428983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grilla_amenazas_naturales_0ead9d3e`).
[^metadata]: Metadatos de geonode:grilla_amenazas_naturales_0ead9d3e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grilla_amenazas_naturales_0ead9d3e/datapackage.json`).
