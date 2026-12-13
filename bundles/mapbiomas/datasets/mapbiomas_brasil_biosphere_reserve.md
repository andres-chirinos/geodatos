---
type: "Dataset"
title: "biosphere_reserve"
description: "Capa vectorial mapbiomas-brasil:biosphere_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/metadata.json"
    title: "Metadatos de mapbiomas-brasil:biosphere_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/datapackage.json"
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
      - "mapbiomas-brasil:biosphere_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3293565
      sha256: "84e7169e93010244246ca2a189c5779b26616f13a7c1dfd1b4966c97faa513a2"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12221131
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 454670
      sha256: "60e2774a662227e3723a9bfdc0c3fa00570798dbf69a7bc0bcdaadf76c5c18ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1396, -33.886, -28.6754, 0.9849]
---

# biosphere_reserve

Capa vectorial mapbiomas-brasil:biosphere_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:biosphere_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.1396, -33.886, -28.6754, 0.9849]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_biosphere_reserve`).
[^metadata]: Metadatos de mapbiomas-brasil:biosphere_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_biosphere_reserve/datapackage.json`).
