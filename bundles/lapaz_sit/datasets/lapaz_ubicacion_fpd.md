---
type: "Dataset"
title: "Ubicacion FPD"
description: "Capa vectorial lapaz:ubicacion_fpd de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/metadata.json"
    title: "Metadatos de lapaz:ubicacion_fpd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicacion FPD"
    alt_label:
      - "lapaz:ubicacion_fpd"
      - "geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 468897
      sha256: "f7c4f6a807521c604899dab3887671aa32f56641f730a61fdba82bb42d4625ee"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3650090
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 146126
      sha256: "e8a1a81d2088c51b0b08b475cbc0a83ae6a467af379f5fa45740ad9fbb5dda9a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170778, -16.599906, -68.029942, -16.442316]
---

# Ubicacion FPD

Capa vectorial lapaz:ubicacion_fpd de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:ubicacion_fpd`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170778, -16.599906, -68.029942, -16.442316]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_ubicacion_fpd`).
[^metadata]: Metadatos de lapaz:ubicacion_fpd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_ubicacion_fpd/datapackage.json`).
