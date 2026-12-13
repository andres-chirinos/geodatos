---
type: "Dataset"
title: "Mapa de Obras Realizadas con el Programa Barrios de Verdad en el Municipio de La Paz"
description: "El mapa presenta información de las áreas donde se realizaron obras con el programa de barrios de verdad, que consiste en un mejoramiento de los barrios mas alejados de la ciudad, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autóno…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/metadata.json"
    title: "Metadatos de geonode:barrios_de_verdadwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Obras Realizadas con el Programa Barrios de Verdad en el Municipio de La Paz"
    alt_label:
      - "geonode:barrios_de_verdadwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93852
      sha256: "488eb2801685a5197715b8f5ef77cd2339eaab834994311ffd73fccf49a0d2f9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 207473
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57193
      sha256: "3155037bdba74e526eefb490415d6201ed95f9541c3457c971bfcdf12aa74cad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171141, -16.547749, -68.03874, -16.442824]
---

# Mapa de Obras Realizadas con el Programa Barrios de Verdad en el Municipio de La Paz

El mapa presenta información de las áreas donde se realizaron obras con el programa de barrios de verdad, que consiste en un mejoramiento de los barrios mas alejados de la ciudad, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:barrios_de_verdadwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-68.171141, -16.547749, -68.03874, -16.442824]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_barrios_de_verdadwgs84`).
[^metadata]: Metadatos de geonode:barrios_de_verdadwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_de_verdadwgs84/datapackage.json`).
