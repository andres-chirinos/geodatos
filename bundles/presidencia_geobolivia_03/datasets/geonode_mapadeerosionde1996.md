---
type: "Dataset"
title: "Mapa de erosión del suelo en Bolivia, 1996"
description: "Este mapa representa el grado de erosión de los suelos en los departamentos de Oruro, Potosi, Chuquisaca y Tarija, se realizó a partir de estudios temáticos (geología, geomorfología, cobertura vegetal, unidades erosivas y pendientes), con el objeto de identificar las zonas de riesgo por erosión. El…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/metadata.json"
    title: "Metadatos de geonode:mapadeerosionde1996 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de erosión del suelo en Bolivia, 1996"
    alt_label:
      - "geonode:mapadeerosionde1996"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 790201
      sha256: "5f0a278da69e68ef378ecb6d83a59e750cf0f5dd8baf7a46c81ef66f67d0f9a4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2549765
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 353026
      sha256: "05ff1cde08610188ea06489a0ec9e9d05e4531f6b755b9cc69710b67e08b678e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.917976, -57.697821, -14.759148]
---

# Mapa de erosión del suelo en Bolivia, 1996

Este mapa representa el grado de erosión de los suelos en los departamentos de Oruro, Potosi, Chuquisaca y Tarija, se realizó a partir de estudios temáticos (geología, geomorfología, cobertura vegetal, unidades erosivas y pendientes), con el objeto de identificar las zonas de riesgo por erosión. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 1996 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:mapadeerosionde1996`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-70.040303, -22.917976, -57.697821, -14.759148]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mapadeerosionde1996`).
[^metadata]: Metadatos de geonode:mapadeerosionde1996 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mapadeerosionde1996/datapackage.json`).
