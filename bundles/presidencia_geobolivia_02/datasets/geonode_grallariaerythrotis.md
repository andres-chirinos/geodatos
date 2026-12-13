---
type: "Dataset"
title: "grallariaerythrotis"
description: "Capa vectorial geonode:grallariaerythrotis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/metadata.json"
    title: "Metadatos de geonode:grallariaerythrotis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "grallariaerythrotis"
    alt_label:
      - "geonode:grallariaerythrotis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34558
      sha256: "806a4ba92acefca511fcab6739f9f29b709ef44b71a2b512454de8f78ce1b58e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 920922
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57354
      sha256: "f44efdba71b7952f082ec4fdeed7952243cbdfa3e4103c67e85755a3d61ceb68"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.141661, -17.916664, -64.149994, -14.099998]
---

# grallariaerythrotis

Capa vectorial geonode:grallariaerythrotis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:grallariaerythrotis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 572
- **Extensión WGS84:** `[-69.141661, -17.916664, -64.149994, -14.099998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grallariaerythrotis`).
[^metadata]: Metadatos de geonode:grallariaerythrotis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grallariaerythrotis/datapackage.json`).
