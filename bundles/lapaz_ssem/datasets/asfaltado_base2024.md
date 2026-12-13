---
type: "Dataset"
title: "base2024"
description: "Capa vectorial asfaltado:base2024 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_base2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_base2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/metadata.json"
    title: "Metadatos de asfaltado:base2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "base2024"
    alt_label:
      - "asfaltado:base2024"
      - "geodatosbolivia_lapaz_ssem_asfaltado_base2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_base2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10951
      sha256: "2cd0db239c79cd2d5d5dbb460e652384bde78c75d36d787bdf1e3d21b960508f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_base2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36984
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_base2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20849
      sha256: "5bcc2e32410d2a0979a1f08884d4b6cebdc2bc90f00b4afce61548e98963f6bb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169183, -16.551561, -68.043434, -16.447184]
---

# base2024

Capa vectorial asfaltado:base2024 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:base2024`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_base2024`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_base2024)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-68.169183, -16.551561, -68.043434, -16.447184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_base2024) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_base2024`).
[^metadata]: Metadatos de asfaltado:base2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_base2024/datapackage.json`).
