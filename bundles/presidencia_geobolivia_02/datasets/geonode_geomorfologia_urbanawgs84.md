---
type: "Dataset"
title: "Mapa Geomorfológico del Área Urbana del Municipio de La Paz"
description: "El mapa presenta información espacial y las características de la distribución de las unidades geomorfológicas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/metadata.json"
    title: "Metadatos de geonode:geomorfologia_urbanawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Geomorfológico del Área Urbana del Municipio de La Paz"
    alt_label:
      - "geonode:geomorfologia_urbanawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19896334
      sha256: "9280b384fd89f8397e0e57b484ef2badfb899f4f83d206c057d0aacddc5593a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73913254
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3105357
      sha256: "2f977bf29b250927ffb90b5d21124db6eae05d116a5fc7fc653b5cda4d63330a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.175617, -16.604245, -68.0252, -16.423629]
---

# Mapa Geomorfológico del Área Urbana del Municipio de La Paz

El mapa presenta información espacial  y las características de la distribución de las unidades geomorfológicas en el área urbana en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:geomorfologia_urbanawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20152
- **Extensión WGS84:** `[-68.175617, -16.604245, -68.0252, -16.423629]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_urbanawgs84`).
[^metadata]: Metadatos de geonode:geomorfologia_urbanawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_urbanawgs84/datapackage.json`).
