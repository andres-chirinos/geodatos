---
type: "Dataset"
title: "riesgo_bofedales"
description: "Capa vectorial sit:riesgo_bofedales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/metadata.json"
    title: "Metadatos de sit:riesgo_bofedales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_bofedales"
    alt_label:
      - "sit:riesgo_bofedales"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2044746
      sha256: "4cd87294c763679a62849173f3f8cacd3f0d8b2e7ff426f81047de6d560ac4bc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6361673
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119730
      sha256: "28cdb5f10a320c1263b912797e2fd8c26ea0915c84193dd29e54d5d2402573ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.134542, -16.457785, -68.085118, -16.418181]
---

# riesgo_bofedales

Capa vectorial sit:riesgo_bofedales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:riesgo_bofedales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 148
- **Extensión WGS84:** `[-68.134542, -16.457785, -68.085118, -16.418181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_bofedales`).
[^metadata]: Metadatos de sit:riesgo_bofedales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_bofedales/datapackage.json`).
