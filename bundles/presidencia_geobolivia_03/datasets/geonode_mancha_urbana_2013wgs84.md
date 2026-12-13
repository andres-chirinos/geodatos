---
type: "Dataset"
title: "Mapa de la Mancha Urbana del Municipio de La Paz_ 2013"
description: "El mapa muestra información de la mancha urbana en el Municipio de La Paz en el año 2013. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_2013wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Mancha Urbana del Municipio de La Paz_ 2013"
    alt_label:
      - "geonode:mancha_urbana_2013wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 461770
      sha256: "429f8df3b7c51d252640b04326785ffbfe30e38c6ccb1e447f181440d3753ced"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 966447
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 156613
      sha256: "0c615ea3da3ab4132354f1bbb1bc60c1af07a1490f4e63e0484eb0e840f1ce60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171715, -16.650817, -67.991903, -16.425751]
---

# Mapa de la Mancha Urbana del Municipio de La Paz_ 2013

El mapa muestra información de la mancha urbana en el Municipio de La Paz en el año 2013. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_2013wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.171715, -16.650817, -67.991903, -16.425751]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2013wgs84`).
[^metadata]: Metadatos de geonode:mancha_urbana_2013wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2013wgs84/datapackage.json`).
