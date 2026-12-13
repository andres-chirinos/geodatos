---
type: "Dataset"
title: "Mapa de las Lineas de Transporte de Micros del Municipio de La Paz"
description: "La configuración topográfica del Municipio de La Paz,ocasionó que la consolidación urbana se asiente en los mapa de descripción de recorrido de los micros en la ciudad de La Paz, sectores denominados \"laderas\", a estos lugares es donde con mayor afluencia llegan las lineas de transporte de Micros.…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/metadata.json"
    title: "Metadatos de geonode:lineas_microswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las Lineas de Transporte de Micros del Municipio de La Paz"
    alt_label:
      - "geonode:lineas_microswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 475310
      sha256: "2304408ed015a5d9889df365dcc96927e317e766f7ee2cc9a8e45af93b5584fb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1151010
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 171939
      sha256: "41512143b87b1447b1f4511f2c79ba2d24d843d015b4adade7483c5bfa443e35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170949, -16.577173, -68.032762, -16.437691]
---

# Mapa de las Lineas de Transporte de Micros del Municipio de La Paz

La configuración topográfica del Municipio de La Paz,ocasionó que la consolidación urbana se asiente en los mapa de descripción de recorrido de los micros en la ciudad de La Paz, sectores denominados "laderas", a estos lugares es donde con mayor afluencia llegan las lineas de transporte de Micros. Sin embargo estas modalidades se transporte atienes rutas de largo recorrido. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_microswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-68.170949, -16.577173, -68.032762, -16.437691]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_microswgs84`).
[^metadata]: Metadatos de geonode:lineas_microswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_microswgs84/datapackage.json`).
