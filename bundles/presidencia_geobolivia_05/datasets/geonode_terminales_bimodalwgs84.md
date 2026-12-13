---
type: "Dataset"
title: "Mapa de Terminales Bimodal en el Municipio de La Paz"
description: "El mapa presenta información de las localización de las terminales Bimodal en la ciudad de La Paz, proyecto del municipio de La Paz. El Gobierno Municipal de La Paz ampliará la Terminal de Buses interdepartamental e internacional con la construcción de una estructura para 19 carriles e igual número…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/metadata.json"
    title: "Metadatos de geonode:terminales_bimodalwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Terminales Bimodal en el Municipio de La Paz"
    alt_label:
      - "geonode:terminales_bimodalwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2183
      sha256: "ab88a53386acd327bc9e1948d78dba3d0ba274787b4dc6c196009923b6946605"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1648
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17109
      sha256: "a32a81abfd18727dc38a835531ec9835cac54049b7c4c09e1bb0956fd72b98ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145257, -16.538454, -68.087414, -16.491318]
---

# Mapa de Terminales Bimodal en el Municipio de La Paz

El mapa presenta información de las localización de las terminales Bimodal en la ciudad de La Paz, proyecto del municipio de La Paz. El Gobierno Municipal de La Paz ampliará la Terminal de Buses interdepartamental e internacional con la construcción de una estructura para 19 carriles e igual número de casetas. El objetivo es que las firmas que trabajan en las calles adyacentes liberen esas vías. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:terminales_bimodalwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.145257, -16.538454, -68.087414, -16.491318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales_bimodalwgs84`).
[^metadata]: Metadatos de geonode:terminales_bimodalwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_bimodalwgs84/datapackage.json`).
