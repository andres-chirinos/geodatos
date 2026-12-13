---
type: "Dataset"
title: "biosphere_reserve"
description: "Capa vectorial mapbiomas-venezuela:biosphere_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:biosphere_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biosphere_reserve"
    alt_label:
      - "mapbiomas-venezuela:biosphere_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 300878
      sha256: "d6aa88acd8f33e256a84665614feb1838f6cd87f8c1fd55f971fe5c320ca0744"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1654660
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46066
      sha256: "deb9d1dc914114327725c620df40a8fc7a310ed8774129dbdbce5e58b46e368c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.6026, 0.6454, -60.5739, 9.8652]
---

# biosphere_reserve

Capa vectorial mapbiomas-venezuela:biosphere_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:biosphere_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.6026, 0.6454, -60.5739, 9.8652]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biosphere_reserve`).
[^metadata]: Metadatos de mapbiomas-venezuela:biosphere_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biosphere_reserve/datapackage.json`).
