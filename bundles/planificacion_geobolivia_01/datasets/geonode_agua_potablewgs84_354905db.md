---
type: "Dataset"
title: "Cobertura de Agua Potable en el área Urbana del Municipio de La Paz (2012)"
description: "Información de la cobertura de la red de agua potable en el Municipio de La Paz, de acuerdo a información proporcionada por la Empresa Pública Social de Agua y Saneamiento (EPSAS), que toma en cuenta tanto a las redes de alta presión, diámetros mayores de distribución de diferentes diámetros que es…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/metadata.json"
    title: "Metadatos de geonode:agua_potablewgs84_354905db en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Agua Potable en el área Urbana del Municipio de La Paz (2012)"
    alt_label:
      - "geonode:agua_potablewgs84_354905db"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 138263
      sha256: "09d3e4ad8d875d64416fdab3ea08a5f7e9f57e61c686bf723dbe7042862ea82a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 370090
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83314
      sha256: "26ddcc1a7a78999b1d85100cce178d9cd579fee758c84b7788a797226249e8dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171021, -16.601641, -68.019487, -16.436977]
---

# Cobertura de Agua Potable en el área Urbana del Municipio de La Paz (2012)

Información de la cobertura de la red de agua potable en el Municipio de La Paz, de acuerdo a información proporcionada por la Empresa Pública Social de Agua y Saneamiento (EPSAS), que toma en cuenta tanto a las redes de alta presión, diámetros mayores de distribución de diferentes diámetros que están en operación, tomado como referencia el año 2012. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:agua_potablewgs84_354905db`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.171021, -16.601641, -68.019487, -16.436977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agua_potablewgs84_354905db`).
[^metadata]: Metadatos de geonode:agua_potablewgs84_354905db en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agua_potablewgs84_354905db/datapackage.json`).
