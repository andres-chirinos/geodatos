---
type: "Dataset"
title: "Tramos patrimoniales"
description: "Tramos Patrimoniales, Informe GAMLP SMCT DFPDCP UPAC No 937/2024."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/metadata.json"
    title: "Metadatos de patrimonio:patrimonio_tramos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramos patrimoniales"
    alt_label:
      - "patrimonio:patrimonio_tramos"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5769
      sha256: "c7680642be9edf098adad46bcdd27c9f9cf91823845a67d04116361696b77a59"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12454
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18504
      sha256: "855394c27b5f8b796fa7397fc9f0c559f1bf0fc6e1aa92329c0263d8b8771bb4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.142697, -16.510267, -68.123546, -16.49055]
---

# Tramos patrimoniales

Tramos Patrimoniales, Informe GAMLP SMCT DFPDCP UPAC No 937/2024.

## Ficha técnica

- **Capa original:** `patrimonio:patrimonio_tramos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.142697, -16.510267, -68.123546, -16.49055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_tramos`).
[^metadata]: Metadatos de patrimonio:patrimonio_tramos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_tramos/datapackage.json`).
