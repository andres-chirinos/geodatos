---
type: "Dataset"
title: "Regiones del Departamento de Pando_ Bolivia"
description: "El mapa muestra las 3 regiones que conforman el departamento de Pando, que son: Amazonia Madre de Dios, Amazonia Tahuamano y Amazonia Manuripi, información elaborada por el Ministerio de Desarrollo Productivo y Economía Plural el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/metadata.json"
    title: "Metadatos de geonode:region_dptopando en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Pando_ Bolivia"
    alt_label:
      - "geonode:region_dptopando"
      - "geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 476636
      sha256: "8f6f62299f30315742ce821078e62310c38bbca63f349b8b81ce6cd2ae6dc7f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 935450
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98058
      sha256: "160895390c0b27cce10f32bfcec82cb19fab066b41a131179f3e9be736616605"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575683, -12.500926, -65.28752, -9.669758]
---

# Regiones del Departamento de Pando_ Bolivia

El mapa muestra las 3 regiones que conforman el departamento de Pando, que son: Amazonia Madre de Dios, Amazonia Tahuamano y Amazonia Manuripi, información elaborada por el Ministerio de Desarrollo Productivo y Economía Plural el año 2013.

## Ficha técnica

- **Capa original:** `geonode:region_dptopando`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.575683, -12.500926, -65.28752, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_dptopando`).
[^metadata]: Metadatos de geonode:region_dptopando en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_dptopando/datapackage.json`).
