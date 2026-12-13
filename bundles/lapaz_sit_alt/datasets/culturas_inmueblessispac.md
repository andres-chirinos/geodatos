---
type: "Dataset"
title: "Inmuebles SISPAC"
description: "Inmuebles del Sistema de Patrimonio y Cultural"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/metadata.json"
    title: "Metadatos de culturas:inmueblesSISPAC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inmuebles SISPAC"
    alt_label:
      - "culturas:inmueblesSISPAC"
      - "geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41932
      sha256: "5a6857b42c9ab8eca01415e07c5bc5d2f1f18a049d8d2d7ee04b3417f089ecc1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 170098
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31586
      sha256: "6285558baa7529497a06d06235c94dae397760ef8391c04364c0082d816f767b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153493, -16.539427, -68.077096, -16.483633]
---

# Inmuebles SISPAC

Inmuebles del Sistema de Patrimonio y Cultural

## Ficha técnica

- **Capa original:** `culturas:inmueblesSISPAC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-68.153493, -16.539427, -68.077096, -16.483633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_inmueblessispac`).
[^metadata]: Metadatos de culturas:inmueblesSISPAC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_inmueblessispac/datapackage.json`).
