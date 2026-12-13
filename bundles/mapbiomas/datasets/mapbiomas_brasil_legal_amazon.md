---
type: "Dataset"
title: "legal_amazon"
description: "Capa vectorial mapbiomas-brasil:legal_amazon de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/metadata.json"
    title: "Metadatos de mapbiomas-brasil:legal_amazon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "legal_amazon"
    alt_label:
      - "mapbiomas-brasil:legal_amazon"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 174428
      sha256: "b3a92a3911206f476dde5b9f221730e3701c23ec29ea4f24ca5bfdcd4d1f22be"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 462808
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73587
      sha256: "12685bfb9caea50ea79526bb1378d88cf5675ac2c66426880671c26d9bba70de"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9909, -18.0418, -44.0, 5.2722]
---

# legal_amazon

Capa vectorial mapbiomas-brasil:legal_amazon de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:legal_amazon`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-73.9909, -18.0418, -44.0, 5.2722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_legal_amazon`).
[^metadata]: Metadatos de mapbiomas-brasil:legal_amazon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_legal_amazon/datapackage.json`).
