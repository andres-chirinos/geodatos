---
type: "Dataset"
title: "Plan de Uso de Suelo - PLUS"
description: "Plan de Uso de Suelo Rural, PLUS Rural"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plus_rural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plus_rural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/metadata.json"
    title: "Metadatos de sit:plus_rural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Uso de Suelo - PLUS"
    alt_label:
      - "sit:plus_rural"
      - "geodatosbolivia_lapaz_sit_alt_sit_plus_rural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plus_rural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1601674
      sha256: "8decf3f8e33ab4a3e9c868fac6d449f86143197d024f6be8656f380854ea3a3d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plus_rural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5098561
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plus_rural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 325611
      sha256: "827a79be3962aad768687482ee80cbaf502520c74072a789033ae57dfbd00127"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.542821, -67.623439, -15.496734]
---

# Plan de Uso de Suelo - PLUS

Plan de Uso de Suelo Rural, PLUS Rural

## Ficha técnica

- **Capa original:** `sit:plus_rural`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_plus_rural`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plus_rural)[^archive]
- **Fecha de archivado:** `2026-09-03`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 251
- **Extensión WGS84:** `[-68.261104, -16.542821, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plus_rural) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plus_rural`).
[^metadata]: Metadatos de sit:plus_rural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plus_rural/datapackage.json`).
