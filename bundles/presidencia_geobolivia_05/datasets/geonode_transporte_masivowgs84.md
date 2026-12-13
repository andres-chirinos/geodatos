---
type: "Dataset"
title: "Mapa de Transporte Masivo en el Municipio de La Paz"
description: "El mapa presenta información de un sistema masivo de transporte por buses de alta capacidad, los corredores de transporte masivo se conformarán por la red de Vías primerias principalmente, de manera que en estos corredores realmente se cuente con una función mixta, pero el transporte público debe s…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/metadata.json"
    title: "Metadatos de geonode:transporte_masivowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Transporte Masivo en el Municipio de La Paz"
    alt_label:
      - "geonode:transporte_masivowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45981
      sha256: "d0401e068c88bd7f9d8458b54f2d89a06e88a5f2ae8906f06911fd02bdeab54d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92361
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41744
      sha256: "488a9a7a331238e2719145a1d83f9bf4e6911e02667a1e95670cd30fa8d0fb7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.23339, -16.578529, -68.044123, -16.456689]
---

# Mapa de Transporte Masivo en el Municipio de La Paz

El mapa presenta información de un sistema masivo de transporte por buses de alta capacidad, los corredores de transporte masivo se conformarán por la red de Vías primerias principalmente, de manera que en estos corredores realmente se cuente con una función mixta, pero el transporte público debe ser el principal protagonista. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:transporte_masivowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.23339, -16.578529, -68.044123, -16.456689]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transporte_masivowgs84`).
[^metadata]: Metadatos de geonode:transporte_masivowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transporte_masivowgs84/datapackage.json`).
