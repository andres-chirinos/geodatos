---
type: "Dataset"
title: "LUSU Predios Patrimoniales"
description: "Capa vectorial sit:lusu_prediospat de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_lusu_prediospat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_lusu_prediospat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/metadata.json"
    title: "Metadatos de sit:lusu_prediospat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUSU Predios Patrimoniales"
    alt_label:
      - "sit:lusu_prediospat"
      - "geodatosbolivia_lapaz_sit_sit_lusu_prediospat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_lusu_prediospat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 532772
      sha256: "6d04c3a761e94cd49bf5613009d34b0f4df885632e6fa7d1c3314ff7f4e4ed2f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_lusu_prediospat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2724942
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_lusu_prediospat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 240087
      sha256: "c2038bcbdd740220ed72111fee214c399fd4cb9369ce96bb64ca1a81d5e546c9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.151158, -16.591479, -68.027195, -16.458977]
---

# LUSU Predios Patrimoniales

Capa vectorial sit:lusu_prediospat de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:lusu_prediospat`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_lusu_prediospat`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_lusu_prediospat)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.151158, -16.591479, -68.027195, -16.458977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_lusu_prediospat) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_lusu_prediospat`).
[^metadata]: Metadatos de sit:lusu_prediospat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_prediospat/datapackage.json`).
