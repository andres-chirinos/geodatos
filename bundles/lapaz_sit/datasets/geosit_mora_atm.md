---
type: "Dataset"
title: "Mora ATM"
description: "Mora ATM Operativo"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_mora_atm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_mora_atm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/metadata.json"
    title: "Metadatos de geosit:mora_atm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mora ATM"
    alt_label:
      - "geosit:mora_atm"
      - "geodatosbolivia_lapaz_sit_geosit_mora_atm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_mora_atm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 146528
      sha256: "b6497d85f8b34fa6fadab1a91b5cb31c8a64f01ed459053a0c92f8133867e98d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_mora_atm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1014597
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_mora_atm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109880
      sha256: "ed8a2ab90f85a6a868be6aa62110267dfc43a54a29787beb8e04c4a3c059ad6c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.122802, -16.555114, -68.028763, -16.490357]
---

# Mora ATM

Mora ATM Operativo

## Ficha técnica

- **Capa original:** `geosit:mora_atm`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_geosit_mora_atm`](https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_mora_atm)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2567
- **Extensión WGS84:** `[-68.122802, -16.555114, -68.028763, -16.490357]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_mora_atm) (`https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_mora_atm`).
[^metadata]: Metadatos de geosit:mora_atm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm/datapackage.json`).
