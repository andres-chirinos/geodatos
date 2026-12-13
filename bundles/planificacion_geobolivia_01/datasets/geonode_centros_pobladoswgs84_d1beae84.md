---
type: "Dataset"
title: "Centros Poblados en el Municipio de La Paz (2013)"
description: "Información geoespacial de los principales centros poblados en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/metadata.json"
    title: "Metadatos de geonode:centros_pobladoswgs84_d1beae84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Poblados en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:centros_pobladoswgs84_d1beae84"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5931
      sha256: "c9a83a90dba485f267bcf956747735e41ccc0b84d57189d5faff09b81eb1d645"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12763
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24306
      sha256: "23c49d4d312f454728b9e6c0313a7d17c5eed6bea0cd9cbe12e0200f4de88d63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.774945, -16.714831, -67.530878, -15.485551]
---

# Centros Poblados en el Municipio de La Paz (2013)

Información geoespacial de los principales centros poblados en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centros_pobladoswgs84_d1beae84`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.774945, -16.714831, -67.530878, -15.485551]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centros_pobladoswgs84_d1beae84`).
[^metadata]: Metadatos de geonode:centros_pobladoswgs84_d1beae84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_pobladoswgs84_d1beae84/datapackage.json`).
