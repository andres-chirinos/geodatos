---
type: "Dataset"
title: "Aeropuertos"
description: "Agencia La Paz Maravillosa, Aeropuertos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_aeropuertos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_aeropuertos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/metadata.json"
    title: "Metadatos de lpm:aeropuertos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aeropuertos"
    alt_label:
      - "lpm:aeropuertos"
      - "geodatosbolivia_lapaz_sit_lpm_aeropuertos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_aeropuertos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3473
      sha256: "cb70de8fd74fe1c5ca048fedabca130b21557877142a0837e9d04f52cf14bb20"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_aeropuertos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1174
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_aeropuertos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18599
      sha256: "998f6b0a2adcad873a99640958f660aad49e8a92249a612c90999a2f87ae71a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.180972, -16.509599, -68.177492, -16.501056]
---

# Aeropuertos

Agencia La Paz Maravillosa, Aeropuertos

## Ficha técnica

- **Capa original:** `lpm:aeropuertos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_aeropuertos`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_aeropuertos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.180972, -16.509599, -68.177492, -16.501056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_aeropuertos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_aeropuertos`).
[^metadata]: Metadatos de lpm:aeropuertos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_aeropuertos/datapackage.json`).
