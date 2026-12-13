---
type: "Dataset"
title: "Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria - 2022"
description: "Información geográfica de los Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria elaborado por el Ministerio de Desarrollo Rural y Tierras (MDRyT) y el Programa Mundial de Alimentos (PMA), hasta junio, 2022. Es la base del Mapa de Vulnerabilidad y permitir…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/metadata.json"
    title: "Metadatos de geonode:2022_iccom en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria - 2022"
    alt_label:
      - "geonode:2022_iccom"
      - "geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1916889
      sha256: "ace83c0a7f81fbd85c7bed4ce19a12f5f713e2d7b8d08569ed52a5d49e9c493a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10223063
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 393291
      sha256: "31f53b98cfe00531990a53883b231bc8334676702a55ab35d573d1217355a6c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria - 2022

Información geográfica de los Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria elaborado por el Ministerio de Desarrollo Rural y Tierras (MDRyT) y el Programa Mundial de Alimentos (PMA), hasta junio, 2022. Es la base del Mapa de Vulnerabilidad y permitirá hacer seguimiento a estos indicadores.

## Ficha técnica

- **Capa original:** `geonode:2022_iccom`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22393
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2022_iccom`).
[^metadata]: Metadatos de geonode:2022_iccom en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2022_iccom/datapackage.json`).
