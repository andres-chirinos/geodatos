---
type: "Dataset"
title: "oecomysphaeotis"
description: "Capa vectorial geonode:oecomysphaeotis de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/metadata.json"
    title: "Metadatos de geonode:oecomysphaeotis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oecomysphaeotis"
    alt_label:
      - "geonode:oecomysphaeotis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 440155
      sha256: "8f2a13abc08c6c469fec56cb3b3102f7389fdc228ea6b685aeb7524cc1f67a26"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12440460
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 747209
      sha256: "3e75e0a0b753e47d685eca98ea95d3b4223278027cb3149b9d0bb76033b7df80"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.774995, -19.816665, -63.241661, -6.491664]
---

# oecomysphaeotis

Capa vectorial geonode:oecomysphaeotis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oecomysphaeotis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13452
- **Extensión WGS84:** `[-76.774995, -19.816665, -63.241661, -6.491664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oecomysphaeotis`).
[^metadata]: Metadatos de geonode:oecomysphaeotis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oecomysphaeotis/datapackage.json`).
