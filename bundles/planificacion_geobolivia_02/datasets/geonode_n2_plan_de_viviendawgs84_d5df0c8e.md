---
type: "Dataset"
title: "N2 plan de vivienda"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/metadata.json"
    title: "Metadatos de geonode:n2_plan_de_viviendawgs84_d5df0c8e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "N2 plan de vivienda"
    alt_label:
      - "geonode:n2_plan_de_viviendawgs84_d5df0c8e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2184
      sha256: "b140e3dfd51dd13f899952031bef142c3b46fac9d9cd01a6d5b17159a02a7887"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 471
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "b253d7d4c605dab7a823e7a090d9b1fff64eb19b5e37ab7801e567cc959a855a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.104117, -16.515692, -68.104117, -16.515692]
---

# N2 plan de vivienda

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:n2_plan_de_viviendawgs84_d5df0c8e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.104117, -16.515692, -68.104117, -16.515692]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_n2_plan_de_viviendawgs84_d5df0c8e`).
[^metadata]: Metadatos de geonode:n2_plan_de_viviendawgs84_d5df0c8e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_n2_plan_de_viviendawgs84_d5df0c8e/datapackage.json`).
