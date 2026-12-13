---
type: "Dataset"
title: "regiones_forestales"
description: "Capa vectorial mapbiomas-argentina:regiones_forestales de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/metadata.json"
    title: "Metadatos de mapbiomas-argentina:regiones_forestales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "regiones_forestales"
    alt_label:
      - "mapbiomas-argentina:regiones_forestales"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2006568
      sha256: "55628c3ecaedd0262237ee73688e5394a88de2162ef984544d4e97f5aa12062f"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9631891
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31214217
      sha256: "41c19e1b38e65e3ee4a12db2a891387d9568f7e508d9b0b3d783bd4420c3852f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5666, -55.0635, -53.6374, -21.9988]
---

# regiones_forestales

Capa vectorial mapbiomas-argentina:regiones_forestales de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:regiones_forestales`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-73.5666, -55.0635, -53.6374, -21.9988]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_regiones_forestales`).
[^metadata]: Metadatos de mapbiomas-argentina:regiones_forestales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_regiones_forestales/datapackage.json`).
