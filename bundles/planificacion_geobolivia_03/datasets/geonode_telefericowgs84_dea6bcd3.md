---
type: "Dataset"
title: "Recorrido de los Teleféricos de la Ciudad de La Paz"
description: "Información geoespacial de las rutas de recorrido de las líneas del teleferico (Rojo, Verde y Amarillo, Celeste) en la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/metadata.json"
    title: "Metadatos de geonode:telefericowgs84_dea6bcd3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recorrido de los Teleféricos de la Ciudad de La Paz"
    alt_label:
      - "geonode:telefericowgs84_dea6bcd3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3209
      sha256: "dea6c400ec64c2fb427acc74409dd3d3cc3df33f1796cf45b7df3c330d6fcc24"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3157
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19228
      sha256: "42548b36598ecc2d2b1b5b1f7a2b3c06a5c4c07e800d1b4eb8a9115b1634a13a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164793, -16.575091, -68.055135, -16.491449]
---

# Recorrido de los Teleféricos de la Ciudad de La Paz

Información geoespacial de las rutas de recorrido de las líneas del teleferico (Rojo, Verde y Amarillo, Celeste) en la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:telefericowgs84_dea6bcd3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.164793, -16.575091, -68.055135, -16.491449]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telefericowgs84_dea6bcd3`).
[^metadata]: Metadatos de geonode:telefericowgs84_dea6bcd3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telefericowgs84_dea6bcd3/datapackage.json`).
