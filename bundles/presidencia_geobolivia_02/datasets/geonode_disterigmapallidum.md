---
type: "Dataset"
title: "disterigmapallidum"
description: "Capa vectorial geonode:disterigmapallidum de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/metadata.json"
    title: "Metadatos de geonode:disterigmapallidum en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "disterigmapallidum"
    alt_label:
      - "geonode:disterigmapallidum"
      - "geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10183
      sha256: "81c90bffdf4f40e47ef35ca2925a08e81549cda6052d943291a72f08f8c4bf9d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 223178
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33306
      sha256: "1b8d34d3793ff9eb7fa481f9156c9b57e38752a4d63ae8aad247bea203ea1eda"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.724994, -16.633331, -67.458327, -15.299998]
---

# disterigmapallidum

Capa vectorial geonode:disterigmapallidum de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:disterigmapallidum`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 152
- **Extensión WGS84:** `[-68.724994, -16.633331, -67.458327, -15.299998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapallidum`).
[^metadata]: Metadatos de geonode:disterigmapallidum en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapallidum/datapackage.json`).
