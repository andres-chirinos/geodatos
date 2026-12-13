---
type: "Dataset"
title: "Texto Planimetrias"
description: "Capa vectorial sit:pl_texto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_texto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_pl_texto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/metadata.json"
    title: "Metadatos de sit:pl_texto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Texto Planimetrias"
    alt_label:
      - "sit:pl_texto"
      - "geodatosbolivia_lapaz_sit_sit_pl_texto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_texto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 207550
      sha256: "9d2c91ed70355be99a51cafe96c8b733d2c79dfde8b67d556a6cf3b2cf65df2b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_texto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1643929
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_texto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 131525
      sha256: "e307754f2043d00ba3fcf5a3d29043f9eabdbfe16d95d1be6545e3172a69ea21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.156081, -16.544006, -68.030594, -16.465564]
---

# Texto Planimetrias

Capa vectorial sit:pl_texto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:pl_texto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_pl_texto`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_texto)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.156081, -16.544006, -68.030594, -16.465564]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_pl_texto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_texto`).
[^metadata]: Metadatos de sit:pl_texto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_texto/datapackage.json`).
