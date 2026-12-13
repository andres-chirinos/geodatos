---
type: "Dataset"
title: "Mapa de Puntos de Monitoreo en el Municipio de La Paz"
description: "El mapa presenta información espacial de las características de la distribución de punto de monitoreo en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/metadata.json"
    title: "Metadatos de geonode:puntos_de_monitoreowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Puntos de Monitoreo en el Municipio de La Paz"
    alt_label:
      - "geonode:puntos_de_monitoreowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13954
      sha256: "ace47ad5a8ee9b5d64a977827fb69465f698c36bec6dacf8ae5fa1ed65c21b59"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47707
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31571
      sha256: "4029a2f1161571c61a88772a8ad78d675c554e5d0d678dc80d9b00979ef1f25b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.183899, -16.616469, -68.002625, -16.429588]
---

# Mapa de Puntos de Monitoreo en el Municipio de La Paz

El mapa presenta información espacial de las características de la distribución de punto de monitoreo en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:puntos_de_monitoreowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-68.183899, -16.616469, -68.002625, -16.429588]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_monitoreowgs84`).
[^metadata]: Metadatos de geonode:puntos_de_monitoreowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_monitoreowgs84/datapackage.json`).
