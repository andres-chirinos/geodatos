---
type: "Dataset"
title: "Aire de rio faja marginal"
description: "Faja marginal en ambos márgenes"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/metadata.json"
    title: "Metadatos de sit:ar_fajamarginal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio faja marginal"
    alt_label:
      - "sit:ar_fajamarginal"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1401271
      sha256: "db6bc47ecac7820e6368ea1ebb5c12898b0fb4d9c0b728c50cc50a9e4b12ca45"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3877571
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 208935
      sha256: "8ff3eaa441d50fd5f0c3b522f23b20ef9b0ace6591544772f2f54fae64681575"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166378, -16.615352, -68.006821, -16.421125]
---

# Aire de rio faja marginal

Faja marginal en ambos márgenes

## Ficha técnica

- **Capa original:** `sit:ar_fajamarginal`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 270
- **Extensión WGS84:** `[-68.166378, -16.615352, -68.006821, -16.421125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_fajamarginal`).
[^metadata]: Metadatos de sit:ar_fajamarginal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajamarginal/datapackage.json`).
