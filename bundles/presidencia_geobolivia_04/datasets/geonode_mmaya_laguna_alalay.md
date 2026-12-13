---
type: "Dataset"
title: "Área de Protección Natural Laguna Alalay y su entorno - GAM Cochabamba"
description: "Información geográfica del Área de Protección Natural Laguna Alalay y su entorno, aprobada mediante la Ordenanza Municipal Nº 567/89 de fecha 2 de junio de 1989, categorizada como Área de Protección Ambiental Laguna Alalay y su entorno."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/metadata.json"
    title: "Metadatos de geonode:mmaya_laguna_alalay en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de Protección Natural Laguna Alalay y su entorno - GAM Cochabamba"
    alt_label:
      - "geonode:mmaya_laguna_alalay"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4647
      sha256: "60fdf5c641a3d298c3b80ab140b94d9e293c993e3fd3f2e9131d45b0c2890ed9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3568
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17478
      sha256: "44abf3731e29c61b738325e4c2ebeddead24a276835002d8c6f07e7af2ed6622"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.14709, -17.419124, -66.126053, -17.399247]
---

# Área de Protección Natural Laguna Alalay y su entorno - GAM Cochabamba

Información geográfica del Área de Protección Natural Laguna Alalay y su entorno, aprobada mediante la Ordenanza Municipal Nº 567/89 de fecha 2 de junio de 1989, categorizada como Área de Protección Ambiental Laguna Alalay y su entorno.

## Ficha técnica

- **Capa original:** `geonode:mmaya_laguna_alalay`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.14709, -17.419124, -66.126053, -17.399247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_laguna_alalay`).
[^metadata]: Metadatos de geonode:mmaya_laguna_alalay en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_laguna_alalay/datapackage.json`).
