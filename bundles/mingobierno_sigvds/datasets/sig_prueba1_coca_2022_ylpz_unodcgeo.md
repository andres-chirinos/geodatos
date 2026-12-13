---
type: "Dataset"
title: "COCA_2022_YLPZ_UNODCgeo"
description: "Capa vectorial SIG_PRUEBA1:COCA_2022_YLPZ_UNODCgeo de SIG-VDS en Gobierno archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:COCA_2022_YLPZ_UNODCgeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "COCA_2022_YLPZ_UNODCgeo"
    alt_label:
      - "SIG_PRUEBA1:COCA_2022_YLPZ_UNODCgeo"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24625821
      sha256: "740385fc5a59c2f65ad9460fb541d6d6e136b96c8399c21dd85324245f38c6ab"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65747956
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5694482
      sha256: "9c7e7e2b9187ca7b8bea36a792d6259b3fff69dbee00c0a33925aae6c6f4259f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.980607, -16.831249, -66.374349, -13.852004]
---

# COCA_2022_YLPZ_UNODCgeo

Capa vectorial SIG_PRUEBA1:COCA_2022_YLPZ_UNODCgeo de SIG-VDS en Gobierno archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:COCA_2022_YLPZ_UNODCgeo`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 62933
- **Extensión WGS84:** `[-68.980607, -16.831249, -66.374349, -13.852004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2022_ylpz_unodcgeo`).
[^metadata]: Metadatos de SIG_PRUEBA1:COCA_2022_YLPZ_UNODCgeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2022_ylpz_unodcgeo/datapackage.json`).
