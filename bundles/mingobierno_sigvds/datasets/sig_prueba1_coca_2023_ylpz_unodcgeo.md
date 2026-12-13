---
type: "Dataset"
title: "COCA_2023_YLPZ_UNODCgeo"
description: "Capa vectorial SIG_PRUEBA1:COCA_2023_YLPZ_UNODCgeo de SIG-VDS en Gobierno archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mingobierno_sigvds"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:COCA_2023_YLPZ_UNODCgeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "COCA_2023_YLPZ_UNODCgeo"
    alt_label:
      - "SIG_PRUEBA1:COCA_2023_YLPZ_UNODCgeo"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28989173
      sha256: "37753dd65dc52897a921be04bd6d7a1f2254a6001967bc6fd18cdb3343a4bd51"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 75668956
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5928812
      sha256: "8b66d933c8f052c4d7f97f1cc7577a5fdb7690c4276db4e34d688145f8527a2a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mingobierno_sigvds.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.983588, -16.831249, -66.373549, -13.851902]
---

# COCA_2023_YLPZ_UNODCgeo

Capa vectorial SIG_PRUEBA1:COCA_2023_YLPZ_UNODCgeo de SIG-VDS en Gobierno archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:COCA_2023_YLPZ_UNODCgeo`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 58766
- **Extensión WGS84:** `[-68.983588, -16.831249, -66.373549, -13.851902]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_ylpz_unodcgeo`).
[^metadata]: Metadatos de SIG_PRUEBA1:COCA_2023_YLPZ_UNODCgeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_ylpz_unodcgeo/datapackage.json`).
