---
type: "Dataset"
title: "Proyectos Finales en el Municipio de La Paz (2013)"
description: "Información geoespacial de proyectos finales realizado en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/metadata.json"
    title: "Metadatos de geonode:proyectos_finalwgs84_19978c03 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Finales en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:proyectos_finalwgs84_19978c03"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13891
      sha256: "0bfa4047620a6b526523b3e1783faf0cb390e3ceef4a0a884c0b95ac4c392c59"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47122
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21121
      sha256: "b86eb9f1ffb31d9e208f6af17ae3b4f56e942bfdb4d8d2a70e0337d74afc30dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166176, -16.572586, -68.033814, -16.457315]
---

# Proyectos Finales en el Municipio de La Paz (2013)

Información geoespacial de proyectos finales realizado en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:proyectos_finalwgs84_19978c03`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 115
- **Extensión WGS84:** `[-68.166176, -16.572586, -68.033814, -16.457315]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_finalwgs84_19978c03`).
[^metadata]: Metadatos de geonode:proyectos_finalwgs84_19978c03 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_finalwgs84_19978c03/datapackage.json`).
