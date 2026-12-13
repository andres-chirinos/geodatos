---
type: "Dataset"
title: "Nueva Restitucion Lineas"
description: "Capa vectorial uatg:lev_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/metadata.json"
    title: "Metadatos de uatg:lev_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Nueva Restitucion Lineas"
    alt_label:
      - "uatg:lev_lineas"
      - "geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7139066
      sha256: "4bbc787ffd2fa9dca5cba56e25c9eee586da3d08322bae14739f7850ad9af1e7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38312900
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2360910
      sha256: "7b78817ba10bddb6d17356b1e2b1f6d889063f19f676407280a19dc5ea7a53cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.133959, -16.569911, -68.02089, -16.459652]
---

# Nueva Restitucion Lineas

Capa vectorial uatg:lev_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `uatg:lev_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 63439
- **Extensión WGS84:** `[-68.133959, -16.569911, -68.02089, -16.459652]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_lev_lineas`).
[^metadata]: Metadatos de uatg:lev_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_lineas/datapackage.json`).
