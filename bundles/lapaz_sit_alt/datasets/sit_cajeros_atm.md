---
type: "Dataset"
title: "Cajeros Automáticos (ATM)"
description: "ATM Cajeros"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/metadata.json"
    title: "Metadatos de sit:cajeros_atm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cajeros Automáticos (ATM)"
    alt_label:
      - "sit:cajeros_atm"
      - "geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57464
      sha256: "1c0142971dc6f6e69ca387d461a39c303e8db2de4039b4e4190663abcf790f80"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 620057
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35432
      sha256: "e1135b31384636e5c83ff50978d8169d39b4193280128845da83de22806b5a47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167681, -16.569492, -68.046481, -16.468839]
---

# Cajeros Automáticos (ATM)

ATM Cajeros

## Ficha técnica

- **Capa original:** `sit:cajeros_atm`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 715
- **Extensión WGS84:** `[-68.167681, -16.569492, -68.046481, -16.468839]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cajeros_atm`).
[^metadata]: Metadatos de sit:cajeros_atm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cajeros_atm/datapackage.json`).
