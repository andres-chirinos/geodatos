---
type: "Dataset"
title: "Plan de Vivienda Urbanización Bicentenario en el Municipio de La Paz"
description: "El mapa presenta información de la localización del proyecto llevado a cabo por el Gobierno Autónomo Municipal de La Paz denominado Plan de Vivienda en la Urbanización Bicentenario, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autó…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/metadata.json"
    title: "Metadatos de geonode:n1_plan_de_viviendawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Vivienda Urbanización Bicentenario en el Municipio de La Paz"
    alt_label:
      - "geonode:n1_plan_de_viviendawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2024
      sha256: "b5409ed2aba79febd5386b1f7cd6814c5e743b4e5f7299b53862f43fddad2cfb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 457
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "94527a78b960b1f45e0cc4df526e6a8bb819f94660a133e4de334185d28b92bf"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.106252, -16.514045, -68.106252, -16.514045]
---

# Plan de Vivienda Urbanización Bicentenario en el Municipio de La Paz

El mapa presenta información de la localización del proyecto llevado a cabo por el Gobierno Autónomo Municipal de La Paz denominado Plan de Vivienda en la Urbanización Bicentenario, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:n1_plan_de_viviendawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.106252, -16.514045, -68.106252, -16.514045]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_n1_plan_de_viviendawgs84`).
[^metadata]: Metadatos de geonode:n1_plan_de_viviendawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n1_plan_de_viviendawgs84/datapackage.json`).
