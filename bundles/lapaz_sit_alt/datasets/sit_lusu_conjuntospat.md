---
type: "Dataset"
title: "LUSU Conjuntos Patrimoniales"
description: "Capa vectorial sit:lusu_conjuntospat de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/metadata.json"
    title: "Metadatos de sit:lusu_conjuntospat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUSU Conjuntos Patrimoniales"
    alt_label:
      - "sit:lusu_conjuntospat"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19160
      sha256: "8518dda35ddbcbbda871acd21d2a12eea409b4de0c43d35c5cac20eb36b5352f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56205
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23847
      sha256: "ea3fa814963acc4c63167539f8822cbc2ea595c30023ee86281d0b4d6dcb93dd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.142826, -16.529353, -68.105128, -16.488283]
---

# LUSU Conjuntos Patrimoniales

Capa vectorial sit:lusu_conjuntospat de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:lusu_conjuntospat`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.142826, -16.529353, -68.105128, -16.488283]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_conjuntospat`).
[^metadata]: Metadatos de sit:lusu_conjuntospat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_conjuntospat/datapackage.json`).
