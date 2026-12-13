---
type: "Dataset"
title: "aphelandrakolobantha"
description: "Capa vectorial geonode:aphelandrakolobantha de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/metadata.json"
    title: "Metadatos de geonode:aphelandrakolobantha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aphelandrakolobantha"
    alt_label:
      - "geonode:aphelandrakolobantha"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15392
      sha256: "8fcc7e610b720a41438b143fc2654291d9805533e1ec730ae3b9d11abb5d64b2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290746
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33894
      sha256: "def3ab8dffbe75117cb37396e1e63d4586b1bd692577d0d5c1d8f165cd7bdd0f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041661, -17.124998, -66.449994, -15.358331]
---

# aphelandrakolobantha

Capa vectorial geonode:aphelandrakolobantha de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:aphelandrakolobantha`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 380
- **Extensión WGS84:** `[-69.041661, -17.124998, -66.449994, -15.358331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrakolobantha`).
[^metadata]: Metadatos de geonode:aphelandrakolobantha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrakolobantha/datapackage.json`).
