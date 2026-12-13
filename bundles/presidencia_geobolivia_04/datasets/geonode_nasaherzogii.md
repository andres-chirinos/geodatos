---
type: "Dataset"
title: "nasaherzogii"
description: "Capa vectorial geonode:nasaherzogii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/metadata.json"
    title: "Metadatos de geonode:nasaherzogii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "nasaherzogii"
    alt_label:
      - "geonode:nasaherzogii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17808
      sha256: "7c2a02363df8d5a6eca8ca187c109414609974f138ed04194a441bd7efc438de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 418414
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43882
      sha256: "969673d96a027a03b9f3f566127d009dc599fd5b7d6ed0f8a3b98ec8346da3c9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.924994, -18.133331, -63.724994, -17.499998]
---

# nasaherzogii

Capa vectorial geonode:nasaherzogii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:nasaherzogii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 708
- **Extensión WGS84:** `[-64.924994, -18.133331, -63.724994, -17.499998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nasaherzogii`).
[^metadata]: Metadatos de geonode:nasaherzogii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaherzogii/datapackage.json`).
