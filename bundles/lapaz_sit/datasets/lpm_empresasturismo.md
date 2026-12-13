---
type: "Dataset"
title: "Empresas de Turismo"
description: "Agencia La Paz Maravillosa, Empresas de Turismo"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_empresasturismo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_empresasturismo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/metadata.json"
    title: "Metadatos de lpm:empresasturismo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Empresas de Turismo"
    alt_label:
      - "lpm:empresasturismo"
      - "geodatosbolivia_lapaz_sit_lpm_empresasturismo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_empresasturismo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24864
      sha256: "78bc00171d5615bb49c159a4be7923fedfd2b1233784a37874836bbcb258c26a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_empresasturismo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117946
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_empresasturismo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24766
      sha256: "d77aa58721cc851945874353fa39ea58ec3b0115b7843e6b6ee8b48a8e1c65d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.143709, -16.567768, -68.076944, -16.478175]
---

# Empresas de Turismo

Agencia La Paz Maravillosa, Empresas de Turismo

## Ficha técnica

- **Capa original:** `lpm:empresasturismo`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_empresasturismo`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_empresasturismo)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 238
- **Extensión WGS84:** `[-68.143709, -16.567768, -68.076944, -16.478175]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_empresasturismo) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_empresasturismo`).
[^metadata]: Metadatos de lpm:empresasturismo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_empresasturismo/datapackage.json`).
