---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia_ 2015"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/metadata.json"
    title: "Metadatos de geonode:linea_at_wgs84_032015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia_ 2015"
    alt_label:
      - "geonode:linea_at_wgs84_032015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 222821
      sha256: "d4392d813a3ed12e667ce452eadf5001e3dbf46025e07e28fc399d9a946c03f8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 503793
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77802
      sha256: "573a54b3a9388150829e1e8bc412db988548d36b9e756d480da9f63f2e73df46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.715684, -14.823186]
---

# Red eléctrica de alta tensión en Bolivia_ 2015

Este mapa representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo del año 2015 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:linea_at_wgs84_032015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 187
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.715684, -14.823186]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_at_wgs84_032015`).
[^metadata]: Metadatos de geonode:linea_at_wgs84_032015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_at_wgs84_032015/datapackage.json`).
