---
type: "Dataset"
title: "Bibliotecas"
description: "Capa vectorial sit:bibliotecas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_bibliotecas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_bibliotecas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/metadata.json"
    title: "Metadatos de sit:bibliotecas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bibliotecas"
    alt_label:
      - "sit:bibliotecas"
      - "geodatosbolivia_lapaz_sit_sit_bibliotecas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_bibliotecas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5435
      sha256: "260f238e258b614c7a2c402b791c24b12b64bd4343884baedf319dc2155b4e05"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_bibliotecas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8340
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_bibliotecas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18322
      sha256: "eb31396268cda527c55505fa7f35952238f68d4271c7c177fdbab5e40f73cb4e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.157825, -16.52368, -68.103742, -16.469253]
---

# Bibliotecas

Capa vectorial sit:bibliotecas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:bibliotecas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_bibliotecas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_bibliotecas)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.157825, -16.52368, -68.103742, -16.469253]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_bibliotecas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_bibliotecas`).
[^metadata]: Metadatos de sit:bibliotecas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_bibliotecas/datapackage.json`).
