---
type: "Dataset"
title: "Rent A-Car"
description: "Agencia La Paz Maravillosa, Rent A-Car"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_rentacar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_rentacar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/metadata.json"
    title: "Metadatos de lpm:rentacar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rent A-Car"
    alt_label:
      - "lpm:rentacar"
      - "geodatosbolivia_lapaz_sit_lpm_rentacar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_rentacar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6175
      sha256: "2a3c790dbe58cd1c838e75d517b2c48b535aa92a67ff38827918cbd406a01713"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_rentacar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8374
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_rentacar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17866
      sha256: "d0a36a631211e475698f8cb7903d6b7624658fc888aebf5bec9aeb3f3c5163ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139, -16.567724, -68.078227, -16.499496]
---

# Rent A-Car

Agencia La Paz Maravillosa, Rent A-Car

## Ficha técnica

- **Capa original:** `lpm:rentacar`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_rentacar`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_rentacar)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.139, -16.567724, -68.078227, -16.499496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_rentacar) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_rentacar`).
[^metadata]: Metadatos de lpm:rentacar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_rentacar/datapackage.json`).
