---
type: "Dataset"
title: "markhurdwgs84"
description: "Capa vectorial geonode:markhurdwgs84 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/metadata.json"
    title: "Metadatos de geonode:markhurdwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "markhurdwgs84"
    alt_label:
      - "geonode:markhurdwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 146578
      sha256: "02be8eb84e98ad9ee61d94c09eeb56e8be9ee703f222d89492b5db3f3ccfcaa8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 495489
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58843
      sha256: "97b1f5744705c6cf351dbe939f96bcb7b4f838e5d2e52c8b9c16a8123ebeb7fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.159981, -16.555276, -68.049995, -16.468589]
---

# markhurdwgs84

Capa vectorial geonode:markhurdwgs84 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:markhurdwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 167
- **Extensión WGS84:** `[-68.159981, -16.555276, -68.049995, -16.468589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_markhurdwgs84`).
[^metadata]: Metadatos de geonode:markhurdwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_markhurdwgs84/datapackage.json`).
