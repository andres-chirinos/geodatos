---
type: "Dataset"
title: "Aspectos Socioeconómicos del departamento de La Paz"
description: "La presente capa contiene en sus campos información referida a la situación Socioeconómica del Departamento disgregada por municipios. Nos permite generar una serie de distintos análisis, como carga poblacional, niveles de desarrollo municipal y vulnerabilidades a ciertos fenómenos efecto del cambi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/metadata.json"
    title: "Metadatos de geonode:nbi_lp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aspectos Socioeconómicos del departamento de La Paz"
    alt_label:
      - "geonode:nbi_lp"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1454933
      sha256: "499aca91a2bbb49dd58ae5003c1e6ad01dfc74401f4524f91bdc934e5e993a7a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4976278
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231531
      sha256: "11c685d74d7d1fcef899c410c327bbb64d98765b4f294ac3774be2b9be61681b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -18.053321, -66.732113, -11.857086]
---

# Aspectos Socioeconómicos del departamento de La Paz

La presente capa contiene en sus campos información referida a la situación Socioeconómica del Departamento disgregada por municipios. Nos permite generar una serie de distintos análisis, como carga poblacional, niveles de desarrollo municipal y vulnerabilidades a ciertos fenómenos efecto del cambio climático

## Ficha técnica

- **Capa original:** `geonode:nbi_lp`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-69.644827, -18.053321, -66.732113, -11.857086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nbi_lp`).
[^metadata]: Metadatos de geonode:nbi_lp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_lp/datapackage.json`).
