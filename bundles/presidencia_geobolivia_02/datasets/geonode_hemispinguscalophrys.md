---
type: "Dataset"
title: "hemispinguscalophrys"
description: "Capa vectorial geonode:hemispinguscalophrys de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/metadata.json"
    title: "Metadatos de geonode:hemispinguscalophrys en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hemispinguscalophrys"
    alt_label:
      - "geonode:hemispinguscalophrys"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32531
      sha256: "2ead627d9906b89b05dc67214b6abdd5ebdee8b25c905a01109bd6164c3aa21f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 766338
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60282
      sha256: "ab1f16b74f04b59920f5c073030543e1961a19e02edad0d5573208cc4bc29cdc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.416661, -17.324998, -65.616661, -14.233331]
---

# hemispinguscalophrys

Capa vectorial geonode:hemispinguscalophrys de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hemispinguscalophrys`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.416661, -17.324998, -65.616661, -14.233331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispinguscalophrys`).
[^metadata]: Metadatos de geonode:hemispinguscalophrys en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispinguscalophrys/datapackage.json`).
