---
type: "Dataset"
title: "Indicadores de pobreza extrema por comunidades_ 2001"
description: "Indicadores de pobreza extrema según el método de las Necesidades Básicas Insatisfechas (NBI), por comunidad, según datos del INE/UDAPE (CNPV 2001). Las categorías se definen de acuerdo al Índice de Necesidades Básicas Insatisfechas (INBI). Creado por el Centro para el Desarrollo y el Medio Ambient…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/metadata.json"
    title: "Metadatos de geonode:pobreza_extrema en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores de pobreza extrema por comunidades_ 2001"
    alt_label:
      - "geonode:pobreza_extrema"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9329623
      sha256: "648fe237aa4cef6874427f55deac356e5646a7235b9932a057ebecb63ff93eb4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33139048
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6961218
      sha256: "d3fe332a86f74cd5ca1e5e08654f82a509b2d1ee8ab6a4cca7555b5b2c14cb18"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Indicadores de pobreza extrema por comunidades_ 2001

Indicadores de pobreza extrema según el método de las Necesidades Básicas Insatisfechas (NBI), por comunidad, según datos del INE/UDAPE (CNPV 2001). Las categorías se definen de acuerdo al Índice de Necesidades Básicas Insatisfechas (INBI). Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:pobreza_extrema`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pobreza_extrema`).
[^metadata]: Metadatos de geonode:pobreza_extrema en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pobreza_extrema/datapackage.json`).
