---
type: "Dataset"
title: "manzanas_ine_2024"
description: "Capa vectorial sit:manzanas_ine_2024 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/metadata.json"
    title: "Metadatos de sit:manzanas_ine_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "manzanas_ine_2024"
    alt_label:
      - "sit:manzanas_ine_2024"
      - "geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17492447
      sha256: "845747cbe601c1e5fc68207ebdfd825492e6371d726d8a59e39d1b3377cdecf2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73126300
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3671076
      sha256: "f5026bb745f453a14beaae1cbe168e80bb6ecf1617aed39039123dafe9350299"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.696623, -16.810113, -67.46786, -15.408607]
---

# manzanas_ine_2024

Capa vectorial sit:manzanas_ine_2024 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:manzanas_ine_2024`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40701
- **Extensión WGS84:** `[-68.696623, -16.810113, -67.46786, -15.408607]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_manzanas_ine_2024`).
[^metadata]: Metadatos de sit:manzanas_ine_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas_ine_2024/datapackage.json`).
