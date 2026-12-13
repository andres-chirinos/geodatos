---
type: "Dataset"
title: "Saneamiento en el Municipio de La Paz"
description: "Estado de Saneamiento en el Municipio de La Paz, Instituto Nacional de Reforma Agraria 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/metadata.json"
    title: "Metadatos de lapaz:saneamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Saneamiento en el Municipio de La Paz"
    alt_label:
      - "lapaz:saneamiento"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51506182
      sha256: "f6f9301d665a0b125a8ccb81ec64d5216d674f976cec3fd023d4c6d276df754c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 128854696
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5130250
      sha256: "79af8fc43913e0fbdd2f94662b780d345abe7c535e5353015dd69eab49487b1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.661835, -67.6235, -15.496899]
---

# Saneamiento en el Municipio de La Paz

Estado de Saneamiento en el Municipio de La Paz, Instituto Nacional de Reforma Agraria 2014.

## Ficha técnica

- **Capa original:** `lapaz:saneamiento`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18770
- **Extensión WGS84:** `[-68.261104, -16.661835, -67.6235, -15.496899]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_saneamiento`).
[^metadata]: Metadatos de lapaz:saneamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_saneamiento/datapackage.json`).
