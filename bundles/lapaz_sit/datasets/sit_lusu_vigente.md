---
type: "Dataset"
title: "LUSU Patrones"
description: "Patrones de asentamiento vigente Ley de Uso Urbano del Suelo."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_lusu_vigente"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_lusu_vigente)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/metadata.json"
    title: "Metadatos de sit:lusu_vigente en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUSU Patrones"
    alt_label:
      - "sit:lusu_vigente"
      - "geodatosbolivia_lapaz_sit_sit_lusu_vigente"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_lusu_vigente/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 964435
      sha256: "ebcaf89cde162a4377551905df8c0b0985fb6c0f4a3dd5e5594e4fd422871c99"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_lusu_vigente/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5073951
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_lusu_vigente/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 381390
      sha256: "526dd65d89fb5764163291e09ce18907809b6a3b3736c2c85e610f956ab88d63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164703, -16.608651, -68.01973, -16.477612]
---

# LUSU Patrones

Patrones de asentamiento vigente Ley de Uso Urbano del Suelo.

## Ficha técnica

- **Capa original:** `sit:lusu_vigente`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_lusu_vigente`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_lusu_vigente)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.164703, -16.608651, -68.01973, -16.477612]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_lusu_vigente) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_lusu_vigente`).
[^metadata]: Metadatos de sit:lusu_vigente en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_lusu_vigente/datapackage.json`).
