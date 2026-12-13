---
type: "Dataset"
title: "Límite del Municipio de La Paz (2013)"
description: "Información geoespacial del limite del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/metadata.json"
    title: "Metadatos de geonode:lapazwgs84_4ca5b2a3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:lapazwgs84_4ca5b2a3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26260
      sha256: "0bcab59cc8a90462c2ee04c7db6475ab2f5edd107977f02e42fac09b2d78bde6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57840
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26049
      sha256: "437e92e70e6e5409021058dd7e3c7d4723bd367846d24a637e5dd7143dfa0bd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Límite del Municipio de La Paz (2013)

Información geoespacial del limite del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lapazwgs84_4ca5b2a3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lapazwgs84_4ca5b2a3`).
[^metadata]: Metadatos de geonode:lapazwgs84_4ca5b2a3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazwgs84_4ca5b2a3/datapackage.json`).
