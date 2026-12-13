---
type: "Dataset"
title: "Flujo Externo en el Municipio de La Paz (2013)"
description: "Información geoespacial del flujo externo, que son las vias de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/metadata.json"
    title: "Metadatos de geonode:flujo_externowgs84_d1ef752b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Flujo Externo en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:flujo_externowgs84_d1ef752b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20002
      sha256: "0e8542d6e33c371417fc1f714822ac229ed841303ce141be98a955bd2a9811bc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65422
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37347
      sha256: "29a2d2465ee8cc6813f0b718105f93464c95da0062cb68949ebb93dbaced35a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.198449, -16.659846, -68.012675, -16.427828]
---

# Flujo Externo en el Municipio de La Paz (2013)

Información geoespacial del flujo externo, que son las vias de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:flujo_externowgs84_d1ef752b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 97
- **Extensión WGS84:** `[-68.198449, -16.659846, -68.012675, -16.427828]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flujo_externowgs84_d1ef752b`).
[^metadata]: Metadatos de geonode:flujo_externowgs84_d1ef752b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_externowgs84_d1ef752b/datapackage.json`).
