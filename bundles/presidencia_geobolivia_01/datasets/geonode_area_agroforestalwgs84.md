---
type: "Dataset"
title: "Mapa Agroforestal del Municipio de La Paz"
description: "El mapa presenta información espacial del área agroforestales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/metadata.json"
    title: "Metadatos de geonode:area_agroforestalwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Agroforestal del Municipio de La Paz"
    alt_label:
      - "geonode:area_agroforestalwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22687
      sha256: "b7c67097c8a5773bf7fabb45e2273df99ac97a5de72e8ce4aa694aacbcb20564"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62811
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42170
      sha256: "b2c836c7477c8003f33705e12245ade302324bf05fe3853d850e13b0de35bf68"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.881225, -15.948284, -67.623648, -15.497]
---

# Mapa Agroforestal del Municipio de La Paz

El mapa presenta información espacial del área agroforestales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:area_agroforestalwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-67.881225, -15.948284, -67.623648, -15.497]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_agroforestalwgs84`).
[^metadata]: Metadatos de geonode:area_agroforestalwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_agroforestalwgs84/datapackage.json`).
