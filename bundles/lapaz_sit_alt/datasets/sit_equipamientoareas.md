---
type: "Dataset"
title: "Areas de equipamiento"
description: "Areas de equipamiento"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/metadata.json"
    title: "Metadatos de sit:equipamientoareas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3003390
      sha256: "676aedfa2d3a76f3cd6684a675f7f2686c062206618bac8dc78c6990044611a6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10306928
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 453982
      sha256: "dfb8da2f61fab08fcfcf64b5c62b8adbb3298b8dcf6ae5c7d8ff86496c7a6e57"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.278256, -16.619053, -67.65633, -15.547812]
---

# Areas de equipamiento

Areas de equipamiento

## Ficha técnica

- **Capa original:** `sit:equipamientoareas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5658
- **Extensión WGS84:** `[-68.278256, -16.619053, -67.65633, -15.547812]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipamientoareas`).
[^metadata]: Metadatos de sit:equipamientoareas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipamientoareas/datapackage.json`).
