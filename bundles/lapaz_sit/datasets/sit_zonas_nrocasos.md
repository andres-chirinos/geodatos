---
type: "Dataset"
title: "Zonas segun numero de casos"
description: "Capa vectorial sit:zonas_nrocasos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_zonas_nrocasos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_zonas_nrocasos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/metadata.json"
    title: "Metadatos de sit:zonas_nrocasos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas segun numero de casos"
    alt_label:
      - "sit:zonas_nrocasos"
      - "geodatosbolivia_lapaz_sit_sit_zonas_nrocasos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_zonas_nrocasos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 230370
      sha256: "eac852142f05a7edefe4491cf0cefcd4d499dc375299633ba519ed0f88928d38"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_zonas_nrocasos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 647502
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_zonas_nrocasos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 154844
      sha256: "ec73421c0655c0b1e78272f4df97219619648c47597f0bb9714cfe4534034e67"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# Zonas segun numero de casos

Capa vectorial sit:zonas_nrocasos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:zonas_nrocasos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_zonas_nrocasos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_zonas_nrocasos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_zonas_nrocasos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_zonas_nrocasos`).
[^metadata]: Metadatos de sit:zonas_nrocasos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_zonas_nrocasos/datapackage.json`).
