---
type: "Dataset"
title: "Ubicación de entidades bancarias en Bolivia_ 2013"
description: "El mapa muestra la distribución espacial de oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/metadata.json"
    title: "Metadatos de geonode:asfi_iefs_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de entidades bancarias en Bolivia_ 2013"
    alt_label:
      - "geonode:asfi_iefs_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 335185
      sha256: "5eab050b8980df664761e34b4b6c5a62fb44e9ad238393113cf21333e904873e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1999389
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72039
      sha256: "6d62ee7e2c838040217325070fffc777d3b9aee37c8fa4b97b1a7a1fd8454552"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.735189, -57.708011, -10.808228]
---

# Ubicación de entidades bancarias en Bolivia_ 2013

El mapa muestra la distribución espacial de oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_iefs_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3900
- **Extensión WGS84:** `[-69.448425, -22.735189, -57.708011, -10.808228]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_iefs_2013`).
[^metadata]: Metadatos de geonode:asfi_iefs_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_iefs_2013/datapackage.json`).
