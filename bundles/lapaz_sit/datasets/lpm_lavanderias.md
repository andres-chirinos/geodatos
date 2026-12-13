---
type: "Dataset"
title: "Lavanderias"
description: "Agencia La Paz Maravillosa, Lavanderias."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_lavanderias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_lavanderias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/metadata.json"
    title: "Metadatos de lpm:lavanderias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lavanderias"
    alt_label:
      - "lpm:lavanderias"
      - "geodatosbolivia_lapaz_sit_lpm_lavanderias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_lavanderias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3902
      sha256: "f858de76f15c9a4eeedeb8112c90504cddc8fe4cd2bf52bcd56bd3c32895ecb6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_lavanderias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3354
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_lavanderias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20547
      sha256: "d7879ba4e361d37d76675b3ba252656f4e9bc15b0387d18153b46c6b370061c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.141883, -16.538634, -68.071344, -16.486788]
---

# Lavanderias

Agencia La Paz Maravillosa, Lavanderias.

## Ficha técnica

- **Capa original:** `lpm:lavanderias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_lavanderias`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_lavanderias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.141883, -16.538634, -68.071344, -16.486788]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_lavanderias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_lavanderias`).
[^metadata]: Metadatos de lpm:lavanderias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lavanderias/datapackage.json`).
