---
type: "Dataset"
title: "Localización de Totorales del Estado Plurinacional de Bolivia, 2016"
description: "Identificación de los totorales que se hallan alrededor del lago Titicaca, información actualizada por el Servicio Nacional de Hidrografia Naval, para fines de planificación."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_totoral"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_totoral)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/metadata.json"
    title: "Metadatos de geonode:totoral en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Totorales del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:totoral"
      - "geodatosbolivia_presidencia_geobolivia_geonode_totoral"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_totoral/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 365303
      sha256: "edc1dabe6948f57d784d1c00ebb592ce9dba735163f4adac107dbcbc12cfd128"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_totoral/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1318852
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_totoral/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98478
      sha256: "94bbc76915659563cbf783275d72f4184d28f38ca49d71114debc24240698452"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034269, -16.820475, -68.568327, -15.246868]
---

# Localización de Totorales del Estado Plurinacional de Bolivia, 2016

Identificación de los totorales que se hallan alrededor del lago Titicaca, información actualizada por el Servicio Nacional de Hidrografia Naval, para fines de planificación.

## Ficha técnica

- **Capa original:** `geonode:totoral`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_totoral`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_totoral)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2993
- **Extensión WGS84:** `[-70.034269, -16.820475, -68.568327, -15.246868]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_totoral) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_totoral`).
[^metadata]: Metadatos de geonode:totoral en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_totoral/datapackage.json`).
