---
type: "Dataset"
title: "Phrynopuslaplacai"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/metadata.json"
    title: "Metadatos de geonode:phrynopuslaplacai_876e82ec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Phrynopuslaplacai"
    alt_label:
      - "geonode:phrynopuslaplacai_876e82ec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3600
      sha256: "808cd31152421191c4c39f6c95d7fbfe7695d2f136bf037297eceedc1840286e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19871
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23313
      sha256: "df01ebff51c5877c64dc193663164ebc6812d1a0ccf35c9cdc0e8a2f6567e6e6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.066661, -16.324998, -67.799994, -16.199998]
---

# Phrynopuslaplacai

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:phrynopuslaplacai_876e82ec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.066661, -16.324998, -67.799994, -16.199998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_phrynopuslaplacai_876e82ec`).
[^metadata]: Metadatos de geonode:phrynopuslaplacai_876e82ec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_phrynopuslaplacai_876e82ec/datapackage.json`).
