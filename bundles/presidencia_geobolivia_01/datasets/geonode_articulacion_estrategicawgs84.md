---
type: "Dataset"
title: "Mapa de Articulación Estratégica del Municipio de La Paz"
description: "El mapa presenta información sobre la articulación estratégica de tipo principal y secundario en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/metadata.json"
    title: "Metadatos de geonode:articulacion_estrategicawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Articulación Estratégica del Municipio de La Paz"
    alt_label:
      - "geonode:articulacion_estrategicawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3359
      sha256: "6cb76d0ac01f807756437d5ca65c0656eccb2359ba61b45d4be65505392fddc6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4732
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22080
      sha256: "e4c4c52898f1d9aa86a13476eb903e2a6c2b1e40fda341227415f32284a5d736"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17588, -16.279009, -67.669435, -15.672756]
---

# Mapa de Articulación Estratégica del Municipio de La Paz

El mapa presenta información sobre la articulación estratégica de tipo principal y secundario en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:articulacion_estrategicawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.17588, -16.279009, -67.669435, -15.672756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_articulacion_estrategicawgs84`).
[^metadata]: Metadatos de geonode:articulacion_estrategicawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_articulacion_estrategicawgs84/datapackage.json`).
