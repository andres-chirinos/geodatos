---
type: "Dataset"
title: "Mancha Urbana del Municipio de La Paz (1973)"
description: "Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1973. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1973wgs84_16372f06 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mancha Urbana del Municipio de La Paz (1973)"
    alt_label:
      - "geonode:mancha_urbana_1973wgs84_16372f06"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31437
      sha256: "c2f8e8dac6dec623911c41242959b2cda2602ebe2a41706b10c959d824a00f2f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66648
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30665
      sha256: "35de723ddef7e8aa6553f2f1c5dcf8c7f96c94f4cf0e13bc7709dad91d11d5d8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169192, -16.549656, -68.057957, -16.460418]
---

# Mancha Urbana del Municipio de La Paz (1973)

Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1973. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1973wgs84_16372f06`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.169192, -16.549656, -68.057957, -16.460418]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1973wgs84_16372f06`).
[^metadata]: Metadatos de geonode:mancha_urbana_1973wgs84_16372f06 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1973wgs84_16372f06/datapackage.json`).
