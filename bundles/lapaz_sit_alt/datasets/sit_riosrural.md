---
type: "Dataset"
title: "Hidrografia Zona Rural"
description: "Capa vectorial sit:riosrural de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riosrural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riosrural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/metadata.json"
    title: "Metadatos de sit:riosrural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidrografia Zona Rural"
    alt_label:
      - "sit:riosrural"
      - "geodatosbolivia_lapaz_sit_alt_sit_riosrural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riosrural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 380661
      sha256: "4c9a8c28ef4cd914a7d8660db1106c93c9a5ed445b4b326158aeb732a4ff2fa8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riosrural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1097269
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riosrural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 132488
      sha256: "a86fba5fec8a74e00fc2283c20aee9c0f4942d1d1a7f1886ff723cbaf66128a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.252314, -17.002159, -67.55588, -15.501916]
---

# Hidrografia Zona Rural

Capa vectorial sit:riosrural de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:riosrural`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riosrural`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riosrural)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 998
- **Extensión WGS84:** `[-68.252314, -17.002159, -67.55588, -15.501916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riosrural) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riosrural`).
[^metadata]: Metadatos de sit:riosrural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosrural/datapackage.json`).
