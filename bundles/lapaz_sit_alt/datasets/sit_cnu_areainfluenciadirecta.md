---
type: "Dataset"
title: "Centralidades Area de Influencia directa"
description: "Centralidades, Area de Influencia directa, SMP"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/metadata.json"
    title: "Metadatos de sit:cnu_areainfluenciadirecta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centralidades Area de Influencia directa"
    alt_label:
      - "sit:cnu_areainfluenciadirecta"
      - "geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 145405
      sha256: "0d6e1c7582083c0f9f05f7d5611f726324aa0cd0a7ef29164d69c95133d79ca9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 479383
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53331
      sha256: "42e3e998d8425a025ce15b1f7c7f7274e65425cb48ef963a0d2bac2311ba120a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169024, -16.589475, -68.043273, -16.468018]
---

# Centralidades Area de Influencia directa

Centralidades, Area de Influencia directa, SMP

## Ficha técnica

- **Capa original:** `sit:cnu_areainfluenciadirecta`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.169024, -16.589475, -68.043273, -16.468018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_areainfluenciadirecta`).
[^metadata]: Metadatos de sit:cnu_areainfluenciadirecta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_areainfluenciadirecta/datapackage.json`).
