---
type: "Dataset"
title: "COCA_2023_TCBBA_UNODCgeo"
description: "Capa vectorial SIG_PRUEBA1:COCA_2023_TCBBA_UNODCgeo de SIG-VDS en Gobierno archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:COCA_2023_TCBBA_UNODCgeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "COCA_2023_TCBBA_UNODCgeo"
    alt_label:
      - "SIG_PRUEBA1:COCA_2023_TCBBA_UNODCgeo"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15396572
      sha256: "4c2d12a476984d883db7c570e4096a4225ae98370684e32f909151f6328cb4f1"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46381703
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5306074
      sha256: "3f61a28f32cdabc2219caffd19f2dcf6a1343a200ac42b9d4c8f17012f394d63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.240582, -17.660641, -63.673485, -16.347683]
---

# COCA_2023_TCBBA_UNODCgeo

Capa vectorial SIG_PRUEBA1:COCA_2023_TCBBA_UNODCgeo de SIG-VDS en Gobierno archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:COCA_2023_TCBBA_UNODCgeo`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 92516
- **Extensión WGS84:** `[-66.240582, -17.660641, -63.673485, -16.347683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_coca_2023_tcbba_unodcgeo`).
[^metadata]: Metadatos de SIG_PRUEBA1:COCA_2023_TCBBA_UNODCgeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_coca_2023_tcbba_unodcgeo/datapackage.json`).
