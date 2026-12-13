---
type: "Dataset"
title: "countries"
description: "Capa vectorial mapbiomas-chaco:countries de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_countries"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_countries)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/metadata.json"
    title: "Metadatos de mapbiomas-chaco:countries en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "countries"
    alt_label:
      - "mapbiomas-chaco:countries"
      - "geodatosbolivia_mapbiomas_mapbiomas_chaco_countries"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_countries/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 257681
      sha256: "f9b606669eb8c21d29d588c6de4d2010b3b415646c80286ac1ed9b60c95249c8"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_countries/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1484911
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_countries/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84103
      sha256: "f32ef64f3b13b9dc92f2695e45e888d9fe2620793be7a18dc94427196a4ce7c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.7201, -33.8686, -55.7623, -17.5406]
---

# countries

Capa vectorial mapbiomas-chaco:countries de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-chaco:countries`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_chaco_countries`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_countries)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.7201, -33.8686, -55.7623, -17.5406]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_countries) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_countries`).
[^metadata]: Metadatos de mapbiomas-chaco:countries en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_countries/datapackage.json`).
