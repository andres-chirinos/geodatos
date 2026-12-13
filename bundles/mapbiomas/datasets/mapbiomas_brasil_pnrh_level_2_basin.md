---
type: "Dataset"
title: "pnrh_level_2_basin"
description: "Capa vectorial mapbiomas-brasil:pnrh_level_2_basin de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/metadata.json"
    title: "Metadatos de mapbiomas-brasil:pnrh_level_2_basin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pnrh_level_2_basin"
    alt_label:
      - "mapbiomas-brasil:pnrh_level_2_basin"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1792678
      sha256: "d13c4acac4349432c00b3d5d63aee6e02b7944166431121fd3de127a467fda6d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7076041
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 771526
      sha256: "767e4cfd2a5575a60906c8b30a0f362d640abee40b96d37fafdaa4b97af9bb80"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9898, -33.7514, -34.7935, 5.2719]
---

# pnrh_level_2_basin

Capa vectorial mapbiomas-brasil:pnrh_level_2_basin de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:pnrh_level_2_basin`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 273
- **Extensión WGS84:** `[-73.9898, -33.7514, -34.7935, 5.2719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_pnrh_level_2_basin`).
[^metadata]: Metadatos de mapbiomas-brasil:pnrh_level_2_basin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_pnrh_level_2_basin/datapackage.json`).
