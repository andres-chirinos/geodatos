---
type: "Dataset"
title: "Mapa de Uso del Suelo Urbano en el Municipio de La Paz"
description: "El mapa presenta información espacial de la identificación del uso del suelo en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/metadata.json"
    title: "Metadatos de geonode:uso_suelo_urbanowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Uso del Suelo Urbano en el Municipio de La Paz"
    alt_label:
      - "geonode:uso_suelo_urbanowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23755022
      sha256: "144d7e4f609d82f1ae5bf5a1bc62be510646d4c24175cd6a88540ff8fcbf97f8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 127266569
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7883103
      sha256: "ec109c2381dcfdacdc840d58494671c95165bbc09e36c4c5503ffd6a9a1b96a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171626, -16.608977, -68.01973, -16.42464]
---

# Mapa de Uso del Suelo Urbano en el Municipio de La Paz

El mapa presenta información espacial de la identificación del uso del suelo en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:uso_suelo_urbanowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 156374
- **Extensión WGS84:** `[-68.171626, -16.608977, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uso_suelo_urbanowgs84`).
[^metadata]: Metadatos de geonode:uso_suelo_urbanowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uso_suelo_urbanowgs84/datapackage.json`).
