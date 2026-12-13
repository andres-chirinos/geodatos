---
type: "Dataset"
title: "Rios Secundarios 2026"
description: "Mapa Hidrográfico del Municipio de La Paz 226, R.E. 0227/2026, SMRGV."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/metadata.json"
    title: "Metadatos de sit:rios_secundarios2026 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios Secundarios 2026"
    alt_label:
      - "sit:rios_secundarios2026"
      - "geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1896213
      sha256: "354995aa2f4e1d5c3ea686ab36315bc315984e3c6fe03ee67a7bfc4335ee910c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4566020
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 385093
      sha256: "348e8829de6fc958a7e10658d1588e7f8f083bfdefb21f4c86744ff6cb5f4654"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17035, -16.618346, -67.936657, -16.31443]
---

# Rios Secundarios 2026

Mapa Hidrográfico del Municipio de La Paz 226, R.E. 0227/2026, SMRGV.

## Ficha técnica

- **Capa original:** `sit:rios_secundarios2026`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2174
- **Extensión WGS84:** `[-68.17035, -16.618346, -67.936657, -16.31443]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rios_secundarios2026`).
[^metadata]: Metadatos de sit:rios_secundarios2026 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_secundarios2026/datapackage.json`).
