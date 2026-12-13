---
type: "Dataset"
title: "Transporte Masivo en el Municipio de La Paz"
description: "Información de un sistema masivo de transporte por buses de alta capacidad, los corredores de transporte masivo se conformarán por la red de Vías primerias principalmente, de manera que en estos corredores realmente se cuente con una función mixta, pero el transporte público debe ser el principal p…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/metadata.json"
    title: "Metadatos de geonode:transporte_masivowgs84_45bd7c8f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transporte Masivo en el Municipio de La Paz"
    alt_label:
      - "geonode:transporte_masivowgs84_45bd7c8f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35136
      sha256: "5749f5fa560374b9e44190d031aa4ce5de252377b7539c6fc216a983e027d49a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92856
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41744
      sha256: "488a9a7a331238e2719145a1d83f9bf4e6911e02667a1e95670cd30fa8d0fb7a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.23339, -16.578529, -68.044123, -16.456689]
---

# Transporte Masivo en el Municipio de La Paz

Información de un sistema masivo de transporte por buses de alta capacidad, los corredores de transporte masivo se conformarán por la red de Vías primerias principalmente, de manera que en estos corredores realmente se cuente con una función mixta, pero el transporte público debe ser el principal protagonista. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:transporte_masivowgs84_45bd7c8f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.23339, -16.578529, -68.044123, -16.456689]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transporte_masivowgs84_45bd7c8f`).
[^metadata]: Metadatos de geonode:transporte_masivowgs84_45bd7c8f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transporte_masivowgs84_45bd7c8f/datapackage.json`).
