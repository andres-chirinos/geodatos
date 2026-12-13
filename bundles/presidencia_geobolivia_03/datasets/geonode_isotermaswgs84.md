---
type: "Dataset"
title: "Mapa de Isotermas del Municipio de La Paz"
description: "El mapa muestra información del la variación de temperaturas representadas por isotermas, el área urbana del Municipio de La Paz presenta climas entre frios a templados. Por las características naturales y geográficas del Municipio, se puede evidenciar que existen variaciones importantes de tempera…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/metadata.json"
    title: "Metadatos de geonode:isotermaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Isotermas del Municipio de La Paz"
    alt_label:
      - "geonode:isotermaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49595
      sha256: "d47e67a7eb7e0fb07193069d3ae3a8c883322cefca63c23f8819b3fb9560f022"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92677
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37753
      sha256: "5501a4a03daf32426da668032c99d8534e26792c86c15020420b28916caa8ee9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.22897, -16.632618, -67.653123, -15.705925]
---

# Mapa de Isotermas del Municipio de La Paz

El mapa muestra información del la variación de temperaturas representadas por isotermas, el área urbana del Municipio de La Paz presenta climas entre frios a templados. Por las características naturales y geográficas del Municipio, se puede evidenciar que existen variaciones importantes de temperatura, es así que el Macrodistrito de Zongo, presenta temperaturas entre los 20ºC hasta los 30ºC y el Macrodistrito de Hampaturi, que presenta temperaturas que oscilan entre los 0ºC hasta los -5ºC.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:isotermaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.22897, -16.632618, -67.653123, -15.705925]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermaswgs84`).
[^metadata]: Metadatos de geonode:isotermaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermaswgs84/datapackage.json`).
