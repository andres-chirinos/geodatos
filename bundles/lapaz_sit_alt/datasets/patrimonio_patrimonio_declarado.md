---
type: "Dataset"
title: "Patrimonio Declarado"
description: "Patrimonio Arquitectónico Urbano declarado por categoria, Informe GAMLP SMCT DFPDCP UPAC No 937/2024"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/metadata.json"
    title: "Metadatos de patrimonio:patrimonio_declarado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio Declarado"
    alt_label:
      - "patrimonio:patrimonio_declarado"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 160920
      sha256: "46d2bd46edfdcd5294e0e63798d11db94579ff088d8e59a48fa698a5cda5cfb2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 761822
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68389
      sha256: "1c4350194a7663bd2d735fd5269d06ccb60da1d86a8adc67a08cbe2eed1fe8d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153506, -16.541081, -68.086082, -16.464551]
---

# Patrimonio Declarado

Patrimonio Arquitectónico Urbano declarado por categoria, Informe GAMLP SMCT DFPDCP UPAC No 937/2024

## Ficha técnica

- **Capa original:** `patrimonio:patrimonio_declarado`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1311
- **Extensión WGS84:** `[-68.153506, -16.541081, -68.086082, -16.464551]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_declarado`).
[^metadata]: Metadatos de patrimonio:patrimonio_declarado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_declarado/datapackage.json`).
