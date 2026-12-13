---
type: "Dataset"
title: "Mapa de Puntos de Control del Municipio de La Paz"
description: "El mapa presenta información espacial de la localización de los puntos de control en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/metadata.json"
    title: "Metadatos de geonode:puntos_de_controlwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Puntos de Control del Municipio de La Paz"
    alt_label:
      - "geonode:puntos_de_controlwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26877
      sha256: "6088363eb2812feebf2c18d1ed320d76363673e78a7d0f04652f4b234508c707"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 105170
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31483
      sha256: "73e57a70b2eb84b6a06076a31a2f086b2fabcc9bd60becc866bb22d75fc18c9f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169668, -16.601706, -68.028428, -16.431969]
---

# Mapa de Puntos de Control del Municipio de La Paz

El mapa presenta información espacial de la localización de los puntos de control en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:puntos_de_controlwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 366
- **Extensión WGS84:** `[-68.169668, -16.601706, -68.028428, -16.431969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_de_controlwgs84`).
[^metadata]: Metadatos de geonode:puntos_de_controlwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_de_controlwgs84/datapackage.json`).
