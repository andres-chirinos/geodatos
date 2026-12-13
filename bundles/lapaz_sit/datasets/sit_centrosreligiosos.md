---
type: "Dataset"
title: "Centros Religiosos"
description: "Capa vectorial sit:centrosreligiosos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_centrosreligiosos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_centrosreligiosos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/metadata.json"
    title: "Metadatos de sit:centrosreligiosos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Religiosos"
    alt_label:
      - "sit:centrosreligiosos"
      - "geodatosbolivia_lapaz_sit_sit_centrosreligiosos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_centrosreligiosos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10292
      sha256: "e495d5b59efbb6ed63224deba55f4688dda6107ad0927b3f05441f73bb2c7819"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_centrosreligiosos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39066
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_centrosreligiosos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24754
      sha256: "10a796d2cc791f892997711c01babd3c5cd145d5280d7fe92c65fab5f1bcc663"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170555, -16.589225, -68.052793, -16.441171]
---

# Centros Religiosos

Capa vectorial sit:centrosreligiosos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:centrosreligiosos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_centrosreligiosos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_centrosreligiosos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 179
- **Extensión WGS84:** `[-68.170555, -16.589225, -68.052793, -16.441171]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_centrosreligiosos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_centrosreligiosos`).
[^metadata]: Metadatos de sit:centrosreligiosos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_centrosreligiosos/datapackage.json`).
