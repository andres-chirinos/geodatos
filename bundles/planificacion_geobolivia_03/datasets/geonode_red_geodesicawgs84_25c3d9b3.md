---
type: "Dataset"
title: "Red Geodésica del Municipio de La Paz"
description: "Información geoespacial de la distribución y localización de la red geodésica, que es un conjunto de puntos ubicados en la superficie terrestre, en los cuales se determinan su posición geográfica (latitud, longitud y elevación) mediante el uso de receptores GPS. La creación de una red geodésica, ti…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/metadata.json"
    title: "Metadatos de geonode:red_geodesicawgs84_25c3d9b3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Geodésica del Municipio de La Paz"
    alt_label:
      - "geonode:red_geodesicawgs84_25c3d9b3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25655
      sha256: "87926942d1d8b09bff54784976f08b63c0274556b20bda67856376e2fd025671"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 299829
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47156
      sha256: "0ad8b71f27f9e5d617e43b5d79126e0343ee943433b8844507892cbb9cbd0b9c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169676, -16.601713, -68.028433, -16.431973]
---

# Red Geodésica del Municipio de La Paz

Información geoespacial de la distribución y localización de la red geodésica, que es un conjunto de puntos ubicados en la superficie terrestre, en los cuales se determinan su posición geográfica (latitud, longitud y elevación) mediante el uso de receptores GPS. La creación de una red geodésica, tiene el objetivo de regular todos los proyectos topográficos y cartográficos, que sean realizados por dependencias estatales, municipales y empresas descentralizadas, para que los mismos queden ligados a un solo sistema de referencia geográfica. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:red_geodesicawgs84_25c3d9b3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 799
- **Extensión WGS84:** `[-68.169676, -16.601713, -68.028433, -16.431973]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesicawgs84_25c3d9b3`).
[^metadata]: Metadatos de geonode:red_geodesicawgs84_25c3d9b3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesicawgs84_25c3d9b3/datapackage.json`).
