---
type: "Dataset"
title: "Hospitales"
description: "La Paz Maravillosa, Hospitales"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_hospitales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_hospitales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/metadata.json"
    title: "Metadatos de lpm:hospitales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hospitales"
    alt_label:
      - "lpm:hospitales"
      - "geodatosbolivia_lapaz_sit_lpm_hospitales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_hospitales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7133
      sha256: "c86b639ccd4e93593c3fa422d0ff7c86fec025d40761ecadaaecdf7b1d779e55"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_hospitales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14863
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_hospitales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20342
      sha256: "fea07d6f453dc2610c5a8654c7e7da26cf33b46005cb42e9b4d1d63c781d6861"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145853, -16.56011, -68.071658, -16.47102]
---

# Hospitales

La Paz Maravillosa, Hospitales

## Ficha técnica

- **Capa original:** `lpm:hospitales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_hospitales`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_hospitales)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.145853, -16.56011, -68.071658, -16.47102]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_hospitales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_hospitales`).
[^metadata]: Metadatos de lpm:hospitales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospitales/datapackage.json`).
