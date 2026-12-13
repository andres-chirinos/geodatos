---
type: "Dataset"
title: "Planimetria linea"
description: "Capa vectorial sit:pl_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_pl_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/metadata.json"
    title: "Metadatos de sit:pl_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetria linea"
    alt_label:
      - "sit:pl_lineas"
      - "geodatosbolivia_lapaz_sit_sit_pl_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 965815
      sha256: "beab75e392c1a0f7a18cd39a531b72c92cc4c23fa34e65775a31df5e49453d59"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4482064
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 164559
      sha256: "6ae08a20f08e39f4145778388e71bbe3d81db478895ea072615906e794f2c583"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.163064, -16.554077, -68.022813, -16.474534]
---

# Planimetria linea

Capa vectorial sit:pl_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:pl_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_pl_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.163064, -16.554077, -68.022813, -16.474534]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_pl_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_lineas`).
[^metadata]: Metadatos de sit:pl_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_lineas/datapackage.json`).
