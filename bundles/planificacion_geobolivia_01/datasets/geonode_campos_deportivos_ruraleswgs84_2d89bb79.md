---
type: "Dataset"
title: "Campos Deportivos en el área Rural del Municipio de La Paz (2013)"
description: "Información geoespacial de la localización de los campos deportivos y complejos , en el area rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/metadata.json"
    title: "Metadatos de geonode:campos_deportivos_ruraleswgs84_2d89bb79 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Campos Deportivos en el área Rural del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:campos_deportivos_ruraleswgs84_2d89bb79"
      - "geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4279
      sha256: "60231da541309673e6f3c1288ad470b0d76d86f148bf7d457bbc85a46682c28a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5981
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19466
      sha256: "6e6a9ef5d5ca05ab7f1474a294b60529d2ec8d27f338baaac81d22f438485aa6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132644, -16.504988, -67.831287, -16.009674]
---

# Campos Deportivos en el área Rural del Municipio de La Paz (2013)

Información geoespacial de la localización de los campos deportivos y complejos , en el area rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:campos_deportivos_ruraleswgs84_2d89bb79`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.132644, -16.504988, -67.831287, -16.009674]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_campos_deportivos_ruraleswgs84_2d89bb79`).
[^metadata]: Metadatos de geonode:campos_deportivos_ruraleswgs84_2d89bb79 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_campos_deportivos_ruraleswgs84_2d89bb79/datapackage.json`).
