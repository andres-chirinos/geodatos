---
type: "Dataset"
title: "Mapa de Retiro Protección del Recurso Hidrico en el Municipio de La Paz"
description: "El mapa presenta información de la protección relacionado con el recurso hidrico en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/metadata.json"
    title: "Metadatos de geonode:retiro_proteccionwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Retiro Protección del Recurso Hidrico en el Municipio de La Paz"
    alt_label:
      - "geonode:retiro_proteccionwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1585545
      sha256: "00c682f6917a7461c1bf09261d813f3c2fd3243a35b239f260b82daa64a1da46"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3300497
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 237785
      sha256: "51050ecbf4c9a2c38e828a68b14ece89210b9c8468319f2863c9cd0a3c9d905d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.253253, -16.573829, -67.553698, -15.573153]
---

# Mapa de Retiro Protección del Recurso Hidrico en el Municipio de La Paz

El mapa presenta información de la protección relacionado con el recurso hidrico en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:retiro_proteccionwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 438
- **Extensión WGS84:** `[-68.253253, -16.573829, -67.553698, -15.573153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_retiro_proteccionwgs84`).
[^metadata]: Metadatos de geonode:retiro_proteccionwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_retiro_proteccionwgs84/datapackage.json`).
