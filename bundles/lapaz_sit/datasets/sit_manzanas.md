---
type: "Dataset"
title: "Manzanas ciudad de La Paz"
description: "Recopilación de manzanas de fuentes varias, para el mapa de La Paz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_manzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_manzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/metadata.json"
    title: "Metadatos de sit:manzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanas ciudad de La Paz"
    alt_label:
      - "sit:manzanas"
      - "geodatosbolivia_lapaz_sit_sit_manzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_manzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5408528
      sha256: "a7ac311305c6deb47c08ed901358029c520287762e1650b56e6732bdd5800479"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_manzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16645248
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_manzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 636184
      sha256: "74955e76b38eb463adeb9be4ff0bd67c95621b46f4d008d34510d8cd9acb00f9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.600438, -67.656207, -15.667501]
---

# Manzanas ciudad de La Paz

Recopilación de manzanas de fuentes varias, para el mapa de La Paz.

## Ficha técnica

- **Capa original:** `sit:manzanas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_manzanas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_manzanas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170934, -16.600438, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_manzanas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_manzanas`).
[^metadata]: Metadatos de sit:manzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_manzanas/datapackage.json`).
