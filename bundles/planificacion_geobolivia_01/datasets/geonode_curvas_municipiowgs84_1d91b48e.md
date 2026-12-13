---
type: "Dataset"
title: "Curvas de Nivel (200 metros) del Municipio de La Paz (2013)"
description: "Información geoespacial de las curvas de nivel cada 200 metros del municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/metadata.json"
    title: "Metadatos de geonode:curvas_municipiowgs84_1d91b48e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Curvas de Nivel (200 metros) del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:curvas_municipiowgs84_1d91b48e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3390791
      sha256: "0e3a9ad458094347899cd49f57ac19c029c769ee06a5c5c351139aa668a4f263"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7661535
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 669128
      sha256: "aa8bdd102175742d52e7886a53c9df97dbd4ec61d416841209641693dbd5b4bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.260837, -16.659057, -67.625844, -15.499624]
---

# Curvas de Nivel (200 metros) del Municipio de La Paz (2013)

Información geoespacial de las curvas de nivel cada 200 metros del municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:curvas_municipiowgs84_1d91b48e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 757
- **Extensión WGS84:** `[-68.260837, -16.659057, -67.625844, -15.499624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvas_municipiowgs84_1d91b48e`).
[^metadata]: Metadatos de geonode:curvas_municipiowgs84_1d91b48e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_municipiowgs84_1d91b48e/datapackage.json`).
