---
type: "Dataset"
title: "Índice de Salud Municipal de Bolivia_ 2016"
description: "El mapa presenta el Índice de Salud Municipal \"ISM\" que orienta sobre la situación global de salud en los municipios (339) de Bolivia. El mismo posibilita establecer respecto a logros relativos un conjunto de indicadores que derivan en la asignación de valores entre 0 y 1, más alto en tanto mejor e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/metadata.json"
    title: "Metadatos de geonode:indice_salud_municipal_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Salud Municipal de Bolivia_ 2016"
    alt_label:
      - "geonode:indice_salud_municipal_2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8184513
      sha256: "791c536cdafe311541a2b658c550f8eee37efd9e9f16560a57ee7c7623c70185"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21908722
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1241416
      sha256: "3788adcad458634de8d5d5e4513b002785b0c9ee318c5d75172144b732f7a430"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Índice de Salud Municipal de Bolivia_ 2016

El mapa presenta el Índice de Salud Municipal "ISM" que orienta sobre la situación global de salud en los municipios (339) de Bolivia. El mismo posibilita establecer respecto a logros relativos un conjunto de indicadores que derivan en la asignación de valores entre 0 y 1, más alto en tanto mejor es la situación relativa de salud del municipio. La clasificación del ISM es: Muy Bajo (0,00 a 0,25), Bajo (0,25 a 0,50), Medio (0,50 a 0,75) y Alto (0,75 a 1,00), solo 17 municipios de un total de 339 tienen el ISM Alto. Elaborado por el Sistema Nacional de Información de Salud (SNIS) del Ministerio de Salud y Deportes para la gestión 2016 en base a un mismo procedimiento metodológico.

## Ficha técnica

- **Capa original:** `geonode:indice_salud_municipal_2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indice_salud_municipal_2016`).
[^metadata]: Metadatos de geonode:indice_salud_municipal_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_salud_municipal_2016/datapackage.json`).
