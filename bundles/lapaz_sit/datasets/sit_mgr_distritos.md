---
type: "Dataset"
title: "mgr_resumen_distritos"
description: "Capa vectorial sit:mgr_distritos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_distritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_distritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/metadata.json"
    title: "Metadatos de sit:mgr_distritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_resumen_distritos"
    alt_label:
      - "sit:mgr_distritos"
      - "geodatosbolivia_lapaz_sit_sit_mgr_distritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_distritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 155266
      sha256: "f162eb450ff60f0b97616e20ce3a976c30399bad1440d8da79d003c44036d9e2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_distritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 460985
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_distritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55664
      sha256: "6f268dc0648ec75822ea509a54ab6f92ad93360f360a9d2c20f1503954a4e7b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# mgr_resumen_distritos

Capa vectorial sit:mgr_distritos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_distritos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mgr_distritos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_distritos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_distritos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_distritos`).
[^metadata]: Metadatos de sit:mgr_distritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_distritos/datapackage.json`).
