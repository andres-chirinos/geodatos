---
type: "Dataset"
title: "Área de Estudio del Municipio de La Paz (2013)"
description: "Información geoespacial de la identificación del área de estudio del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/metadata.json"
    title: "Metadatos de geonode:area_en_estudiowgs84_fad2499f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de Estudio del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:area_en_estudiowgs84_fad2499f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26205
      sha256: "99e0fb32af54e7955d72503d93ddd49336135f108c3d7f2753ee2cdb72b155aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57848
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26104
      sha256: "9ee1702156448c1c35fa7689b07552b80ad18831159bf9d4c0fcaa8c8da6c670"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Área de Estudio del Municipio de La Paz (2013)

Información geoespacial de la identificación del área de estudio del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:area_en_estudiowgs84_fad2499f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_en_estudiowgs84_fad2499f`).
[^metadata]: Metadatos de geonode:area_en_estudiowgs84_fad2499f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_en_estudiowgs84_fad2499f/datapackage.json`).
