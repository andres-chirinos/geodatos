---
type: "Dataset"
title: "Red eléctrica de media tensión en Bolivia_ 2017"
description: "Este mapa representa la distribución espacial de la red eléctrica de media tensión para el suministro de energía en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2017 a escala 1:4500000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/metadata.json"
    title: "Metadatos de geonode:lineas_mt_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de media tensión en Bolivia_ 2017"
    alt_label:
      - "geonode:lineas_mt_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18530024
      sha256: "1eae65886b7e4903a5870147f6d5c6c83ca5f2d270768962f8bb2b32a9b7b3a2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 132413395
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3974174
      sha256: "8185968cb451e91744a7a654b2c0cd91fce71de54b971d53909a6c1d07fc32a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.535837, -22.865613, -57.700456, -10.924776]
---

# Red eléctrica de media tensión en Bolivia_ 2017

Este mapa representa la distribución espacial de la red eléctrica de media tensión para el suministro de energía en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2017 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:lineas_mt_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 273611
- **Extensión WGS84:** `[-69.535837, -22.865613, -57.700456, -10.924776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2017`).
[^metadata]: Metadatos de geonode:lineas_mt_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2017/datapackage.json`).
