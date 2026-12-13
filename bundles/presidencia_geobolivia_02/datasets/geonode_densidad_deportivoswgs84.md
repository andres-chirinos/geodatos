---
type: "Dataset"
title: "Mapa de Densidad Deportiva en el Municipio de La Paz"
description: "El mapa presenta información sobre la densidad deportiva que hay en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/metadata.json"
    title: "Metadatos de geonode:densidad_deportivoswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Densidad Deportiva en el Municipio de La Paz"
    alt_label:
      - "geonode:densidad_deportivoswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12899
      sha256: "87ff0c7297a8877250d4f1f44f4fcca09fc8d48e55493dab768cb916216bac44"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40198
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31986
      sha256: "3c3b7a50dde0e222531ba54aefa3b63d140c0115b0a931172bc6826046246744"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.174103, -16.589137, -67.826745, -16.008126]
---

# Mapa de Densidad Deportiva en el Municipio de La Paz

El mapa presenta información sobre la densidad deportiva que hay en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_deportivoswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-68.174103, -16.589137, -67.826745, -16.008126]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_deportivoswgs84`).
[^metadata]: Metadatos de geonode:densidad_deportivoswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_deportivoswgs84/datapackage.json`).
