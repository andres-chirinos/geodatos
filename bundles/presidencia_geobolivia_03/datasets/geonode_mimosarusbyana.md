---
type: "Dataset"
title: "mimosarusbyana"
description: "Capa vectorial geonode:mimosarusbyana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/metadata.json"
    title: "Metadatos de geonode:mimosarusbyana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mimosarusbyana"
    alt_label:
      - "geonode:mimosarusbyana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6943
      sha256: "adf40d25acaa4e3ab19019f28c7ecaeab0dcfba097f22d8bbf8b444e2dfd6626"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 130460
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27826
      sha256: "cd68891bf1dcf9f2a1be5e6f1217440981f1d0505fa15e8e36ef41223d2067f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.866661, -16.874998, -66.749994, -15.866664]
---

# mimosarusbyana

Capa vectorial geonode:mimosarusbyana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mimosarusbyana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-67.866661, -16.874998, -66.749994, -15.866664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosarusbyana`).
[^metadata]: Metadatos de geonode:mimosarusbyana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarusbyana/datapackage.json`).
