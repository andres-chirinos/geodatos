---
type: "Dataset"
title: "Mapa de localización de mercados Bolivia, 2017"
description: "Este mapa localiza los mercados populares que se hallan en el territorio nacional, donde se desarrollan diferentes actvidades económicas, datos actualizados por el Ministerio de Desarrollo Productivo y Economia Plural a marzo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mercado2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mercado2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/metadata.json"
    title: "Metadatos de geonode:mercado2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de localización de mercados Bolivia, 2017"
    alt_label:
      - "geonode:mercado2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mercado2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mercado2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40639
      sha256: "b979ae317c638f44f14997ab38516360b08f313bed27a2e255256b1bedfab784"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mercado2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 190271
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mercado2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31817
      sha256: "ae5175ef33a20cbebcf5c20c333ba8597f209e04459f8e8031e32ba629f5e2d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.085864, -22.743541, -57.712068, -10.817612]
---

# Mapa de localización de mercados Bolivia, 2017

Este mapa localiza los mercados populares  que se hallan en el territorio nacional, donde se desarrollan diferentes actvidades económicas, datos actualizados por el Ministerio de Desarrollo Productivo y Economia Plural a marzo 2017.

## Ficha técnica

- **Capa original:** `geonode:mercado2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mercado2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mercado2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 628
- **Extensión WGS84:** `[-69.085864, -22.743541, -57.712068, -10.817612]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mercado2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mercado2017`).
[^metadata]: Metadatos de geonode:mercado2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercado2017/datapackage.json`).
