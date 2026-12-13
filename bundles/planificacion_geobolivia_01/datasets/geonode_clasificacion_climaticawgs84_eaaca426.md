---
type: "Dataset"
title: "Clasificación Climática del Municipio de La Paz - Según Koppen (2013)"
description: "La clasificación climática de Köppen, fue establecida en 1900 por el científico ruso de origen alemán, Wladimir Peter Köppen. La misma consiste en una clasificación que identifica cada tipo de clima con una serie de letras, que indican el comportamiento de temperaturas y precipitaciones. Elaborado…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/metadata.json"
    title: "Metadatos de geonode:clasificacion_climaticawgs84_eaaca426 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clasificación Climática del Municipio de La Paz - Según Koppen (2013)"
    alt_label:
      - "geonode:clasificacion_climaticawgs84_eaaca426"
      - "geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38168
      sha256: "f7ac0119c4208aa486d5a74cd071ceacc3e3daa0cd2459a5ab846784d640de9a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90298
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40732
      sha256: "80e6547866571c2cb0172bdeaca11122515a6bff8ca1ce1cc21ba2bac8a9b324"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Clasificación Climática del Municipio de La Paz - Según Koppen (2013)

La clasificación climática de Köppen, fue establecida en 1900 por el científico ruso de origen alemán, Wladimir Peter Köppen. La misma consiste en una clasificación que identifica cada tipo de clima con una serie de letras, que indican el comportamiento de temperaturas y precipitaciones. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:clasificacion_climaticawgs84_eaaca426`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climaticawgs84_eaaca426`).
[^metadata]: Metadatos de geonode:clasificacion_climaticawgs84_eaaca426 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climaticawgs84_eaaca426/datapackage.json`).
