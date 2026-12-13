---
type: "Dataset"
title: "Mapa Urbano Intensivo del Municipio de La Paz"
description: "El mapa presenta información espacial de la distribución de la mayor concntración de población en el área urbana, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/metadata.json"
    title: "Metadatos de geonode:urbano_intensivowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Urbano Intensivo del Municipio de La Paz"
    alt_label:
      - "geonode:urbano_intensivowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2387871
      sha256: "4968a8e274d125fa52407fdf2fdba949cae9d6ee0d44b77d3a8a52e641307272"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6619457
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 959505
      sha256: "a76817d4d952b2d6440a9a01b9ad97a12187107154dc3028e9e4080c8d941781"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171589, -16.593931, -68.025365, -16.436958]
---

# Mapa Urbano Intensivo del Municipio de La Paz

El mapa presenta información espacial de la distribución de la mayor concntración de población en el área urbana, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:urbano_intensivowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9329
- **Extensión WGS84:** `[-68.171589, -16.593931, -68.025365, -16.436958]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano_intensivowgs84`).
[^metadata]: Metadatos de geonode:urbano_intensivowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_intensivowgs84/datapackage.json`).
