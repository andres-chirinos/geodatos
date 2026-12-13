---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia_ 2017"
description: "Este mapa representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos ac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/metadata.json"
    title: "Metadatos de geonode:lineas_at_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia_ 2017"
    alt_label:
      - "geonode:lineas_at_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 252170
      sha256: "7941a1d88a600e154802e68d23d006b6b1013331d2f7a5e3260a874e9a71d03c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 606601
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90832
      sha256: "e8b4507b923b0184d02834d9c12765e83592c3ad91d847ad04f5cc17b44558a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.715684, -14.340621]
---

# Red eléctrica de alta tensión en Bolivia_ 2017

Este mapa representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo del año 2017 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:lineas_at_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.715684, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_at_2017`).
[^metadata]: Metadatos de geonode:lineas_at_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_at_2017/datapackage.json`).
