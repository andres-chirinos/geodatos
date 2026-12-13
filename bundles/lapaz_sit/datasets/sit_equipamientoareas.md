---
type: "Dataset"
title: "Areas de equipamiento"
description: "Areas de equipamiento"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_equipamientoareas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_equipamientoareas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/metadata.json"
    title: "Metadatos de sit:equipamientoareas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas de equipamiento"
    alt_label:
      - "sit:equipamientoareas"
      - "geodatosbolivia_lapaz_sit_sit_equipamientoareas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_equipamientoareas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2822364
      sha256: "658c74b96a6368597dd5112764a7d96a2dfbe5bda7bb128bcaa73f44442812b0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_equipamientoareas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9581702
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_equipamientoareas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 400399
      sha256: "74602eb5e5e17abfd8640dd4a331ec277a67854f2c320dce2510f536c1fe0419"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.278256, -16.619053, -67.667517, -15.547812]
---

# Areas de equipamiento

Areas de equipamiento

## Ficha técnica

- **Capa original:** `sit:equipamientoareas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_equipamientoareas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_equipamientoareas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.278256, -16.619053, -67.667517, -15.547812]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_equipamientoareas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_equipamientoareas`).
[^metadata]: Metadatos de sit:equipamientoareas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equipamientoareas/datapackage.json`).
