---
type: "Dataset"
title: "department"
description: "Capa vectorial mapbiomas-argentina:department de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_department"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_department)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/metadata.json"
    title: "Metadatos de mapbiomas-argentina:department en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "department"
    alt_label:
      - "mapbiomas-argentina:department"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_department"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_department/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7195908
      sha256: "bf9d06e9e0dac43019d7c222108142d1a8067756e141dc73941e35494a7b7ecd"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_department/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43792297
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_department/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2080315
      sha256: "0fe7f462776e44a98d74bc7f9372e48902005898c6fc3d2612061508440abb65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5666, -55.0635, -53.6374, -21.7809]
---

# department

Capa vectorial mapbiomas-argentina:department de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:department`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_department`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_department)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 446
- **Extensión WGS84:** `[-73.5666, -55.0635, -53.6374, -21.7809]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_department) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_department`).
[^metadata]: Metadatos de mapbiomas-argentina:department en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_department/datapackage.json`).
