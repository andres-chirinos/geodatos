---
type: "Dataset"
title: "Restaurantes"
description: "Agencia La Paz Maravillosa"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_restaurantes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_restaurantes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/metadata.json"
    title: "Metadatos de lpm:restaurantes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restaurantes"
    alt_label:
      - "lpm:restaurantes"
      - "geodatosbolivia_lapaz_sit_lpm_restaurantes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_restaurantes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31972
      sha256: "408204c52e56eebf15ac0e40366e3641cfd96835b534b818a1327086f733278d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_restaurantes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 184466
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_restaurantes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32083
      sha256: "79e97aea215b0727aeebdfac867cdbc078bf8d0e975001af1540d59e93aacdda"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.142468, -16.56799, -68.062045, -16.480163]
---

# Restaurantes

Agencia La Paz Maravillosa

## Ficha técnica

- **Capa original:** `lpm:restaurantes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_restaurantes`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_restaurantes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 427
- **Extensión WGS84:** `[-68.142468, -16.56799, -68.062045, -16.480163]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_restaurantes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_restaurantes`).
[^metadata]: Metadatos de lpm:restaurantes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_restaurantes/datapackage.json`).
