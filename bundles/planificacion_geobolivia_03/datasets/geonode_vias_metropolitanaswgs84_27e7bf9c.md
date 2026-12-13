---
type: "Dataset"
title: "Vías Metropolitanas en el Municipio de La Paz (2013)"
description: "Información geoespacial de las vías metropolitanas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/metadata.json"
    title: "Metadatos de geonode:vias_metropolitanaswgs84_27e7bf9c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías Metropolitanas en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:vias_metropolitanaswgs84_27e7bf9c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54365
      sha256: "f1af48135c25597145826a4829d7773fe40a7cca4f2ee014c0427e83eea66095"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 128176
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68734
      sha256: "e78fe22005c00ef517dfa45848fa74106dc787c720ed64f7c0a689544c0a7b4d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.513136, -17.875131, -66.816007, -14.45407]
---

# Vías Metropolitanas en el Municipio de La Paz (2013)

Información geoespacial de las vías metropolitanas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:vias_metropolitanaswgs84_27e7bf9c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.513136, -17.875131, -66.816007, -14.45407]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_metropolitanaswgs84_27e7bf9c`).
[^metadata]: Metadatos de geonode:vias_metropolitanaswgs84_27e7bf9c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_metropolitanaswgs84_27e7bf9c/datapackage.json`).
