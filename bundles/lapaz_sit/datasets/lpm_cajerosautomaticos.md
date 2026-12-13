---
type: "Dataset"
title: "Cajeros Automaticos"
description: "Agencia La Paz maravillosa, Cajeros Automáticos, ATM"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/metadata.json"
    title: "Metadatos de lpm:cajerosautomaticos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cajeros Automaticos"
    alt_label:
      - "lpm:cajerosautomaticos"
      - "geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10144
      sha256: "a6b72504418d9ee18abe24c77b12e48b02ae7fb3b753f2434e19bd48f3dc2647"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39202
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21407
      sha256: "674a40e0fb330f0b7a2c7af069690815c75659d3f9ec57a3520c76488449c9ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.146527, -16.545501, -68.071478, -16.477545]
---

# Cajeros Automaticos

Agencia La Paz maravillosa, Cajeros Automáticos, ATM

## Ficha técnica

- **Capa original:** `lpm:cajerosautomaticos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 99
- **Extensión WGS84:** `[-68.146527, -16.545501, -68.071478, -16.477545]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_cajerosautomaticos`).
[^metadata]: Metadatos de lpm:cajerosautomaticos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_cajerosautomaticos/datapackage.json`).
