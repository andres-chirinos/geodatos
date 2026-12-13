---
type: "Dataset"
title: "Mapa de Curvas de Nivel (200 metros) del Municipio de La Paz"
description: "Representación cartográfica de las curvas de nivel cada 200 metros del municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/metadata.json"
    title: "Metadatos de geonode:curvas_municipiowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Curvas de Nivel (200 metros) del Municipio de La Paz"
    alt_label:
      - "geonode:curvas_municipiowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3856402
      sha256: "2e5170e3b2662963f217441eacaf8a9deb0013674035e7e2c997f9ea3c32f7b2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7650288
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 669128
      sha256: "aa8bdd102175742d52e7886a53c9df97dbd4ec61d416841209641693dbd5b4bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.260837, -16.659057, -67.625844, -15.499624]
---

# Mapa de Curvas de Nivel (200 metros) del Municipio de La Paz

Representación cartográfica de las curvas de nivel cada 200 metros del municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:curvas_municipiowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 757
- **Extensión WGS84:** `[-68.260837, -16.659057, -67.625844, -15.499624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvas_municipiowgs84`).
[^metadata]: Metadatos de geonode:curvas_municipiowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_municipiowgs84/datapackage.json`).
