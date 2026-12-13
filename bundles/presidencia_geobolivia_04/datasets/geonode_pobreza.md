---
type: "Dataset"
title: "Indicadores de pobreza por comunidades_ 2001"
description: "Indicadores de pobreza según el método de las Necesidades Básicas Insatisfechas (NBI), por comunidad, según datos del INE/UDAPE (CNPV 2001). Las categorías se definen de acuerdo al Índice de Necesidades Básicas Insatisfechas (INBI). Creado por el Centro para el Desarrollo y el Medio Ambiente de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pobreza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pobreza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/metadata.json"
    title: "Metadatos de geonode:pobreza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores de pobreza por comunidades_ 2001"
    alt_label:
      - "geonode:pobreza"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pobreza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pobreza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9329223
      sha256: "d08ee111ce7307b648df4346d428ed2fb370a8fae0c30dc5dd47051ae466a25f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pobreza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32909525
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pobreza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6962801
      sha256: "5a97bda7abe8576d948bf618c0f9470b18a10ee4b7fe5125f4dfdcdc5463ebe5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Indicadores de pobreza por comunidades_ 2001

Indicadores de pobreza según el método de las Necesidades Básicas Insatisfechas (NBI), por comunidad, según datos del INE/UDAPE (CNPV 2001). Las categorías se definen de acuerdo al Índice de Necesidades Básicas Insatisfechas (INBI). Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:pobreza`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pobreza`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pobreza)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pobreza) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pobreza`).
[^metadata]: Metadatos de geonode:pobreza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza/datapackage.json`).
