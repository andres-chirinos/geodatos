---
type: "Dataset"
title: "quinua"
description: "Capa vectorial geonode:quinua de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quinua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_quinua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/metadata.json"
    title: "Metadatos de geonode:quinua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "quinua"
    alt_label:
      - "geonode:quinua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_quinua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quinua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2552520
      sha256: "5133d45cbee78d2073cb2ef16933cdb8a3cfc80968dbb4fc224e50b784c9d9af"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quinua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5789838
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quinua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452943
      sha256: "15546d94962265fe2a54016ff2025ba6304e8725bacf0852f5e6c39b612464e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.469058, -22.906453, -64.707607, -15.534784]
---

# quinua

Capa vectorial geonode:quinua de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:quinua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_quinua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quinua)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-69.469058, -22.906453, -64.707607, -15.534784]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_quinua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quinua`).
[^metadata]: Metadatos de geonode:quinua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua/datapackage.json`).
