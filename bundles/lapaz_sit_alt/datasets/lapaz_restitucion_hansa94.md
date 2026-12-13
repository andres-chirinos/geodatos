---
type: "Dataset"
title: "Restitucion Hansa 1994"
description: "Restitución Hansa 1994"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/metadata.json"
    title: "Metadatos de lapaz:restitucion_hansa94 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restitucion Hansa 1994"
    alt_label:
      - "lapaz:restitucion_hansa94"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17374387
      sha256: "1be76e5b462aa68b862dadcabaf7317dcbc300cc8394954037797b9c29577555"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 80689188
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1093561
      sha256: "2f0e1cc091c11e5c13ec4ca21ddbde7b9d9bf967c9ef54c8e0e827f1e042bd6a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.156695, -16.55464, -68.072097, -16.50498]
---

# Restitucion Hansa 1994

Restitución Hansa 1994

## Ficha técnica

- **Capa original:** `lapaz:restitucion_hansa94`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.156695, -16.55464, -68.072097, -16.50498]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_hansa94`).
[^metadata]: Metadatos de lapaz:restitucion_hansa94 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_hansa94/datapackage.json`).
