---
type: "Dataset"
title: "phrynopusadenopleurus"
description: "Capa vectorial geonode:phrynopusadenopleurus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/metadata.json"
    title: "Metadatos de geonode:phrynopusadenopleurus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phrynopusadenopleurus"
    alt_label:
      - "geonode:phrynopusadenopleurus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3025
      sha256: "94578667dff25522ac2cb3eb25e7f9e9f5d9dac7efe8c34870dff8726e7a364a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12120
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23033
      sha256: "316f0ccab7e3430b950655db500ed1f2421abaa2acd28cadb7ce87629d9ec744"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.383327, -17.558331, -65.208327, -17.408331]
---

# phrynopusadenopleurus

Capa vectorial geonode:phrynopusadenopleurus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phrynopusadenopleurus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-65.383327, -17.558331, -65.208327, -17.408331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopusadenopleurus`).
[^metadata]: Metadatos de geonode:phrynopusadenopleurus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopusadenopleurus/datapackage.json`).
