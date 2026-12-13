---
type: "Dataset"
title: "Distribucion de Oxigeno"
description: "Capa vectorial sit:distribucionoxigeno de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_distribucionoxigeno"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_distribucionoxigeno)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/metadata.json"
    title: "Metadatos de sit:distribucionoxigeno en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribucion de Oxigeno"
    alt_label:
      - "sit:distribucionoxigeno"
      - "geodatosbolivia_lapaz_sit_sit_distribucionoxigeno"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_distribucionoxigeno/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3077
      sha256: "f8c807c994464d98b047f2917364174f6ae5243913dafae1266394b4763a7879"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_distribucionoxigeno/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2168
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_distribucionoxigeno/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20291
      sha256: "330f887888dd446fe5b5e04e58e0a228fb5bfcfeeaff196a209fbaf481dd4640"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20693, -16.54426, -68.077136, -16.48887]
---

# Distribucion de Oxigeno

Capa vectorial sit:distribucionoxigeno de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:distribucionoxigeno`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_distribucionoxigeno`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_distribucionoxigeno)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.20693, -16.54426, -68.077136, -16.48887]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_distribucionoxigeno) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_distribucionoxigeno`).
[^metadata]: Metadatos de sit:distribucionoxigeno en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distribucionoxigeno/datapackage.json`).
