---
type: "Dataset"
title: "political-level-2"
description: "Capa vectorial mapbiomas-pampa:political-level-2 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/metadata.json"
    title: "Metadatos de mapbiomas-pampa:political-level-2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political-level-2"
    alt_label:
      - "mapbiomas-pampa:political-level-2"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6146629
      sha256: "6ab3d85e3f5ccec1f5f09d46ca758320a242b8db492d2f50bf692cdd7f01cd61"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35264110
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2996435
      sha256: "7627c6f9d8e61bf47504426bc4eda7955c69aa8df06ad4c1df3b6f06631ad1bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0046, -50.0527, -27.3991]
---

# political-level-2

Capa vectorial mapbiomas-pampa:political-level-2 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:political-level-2`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1139
- **Extensión WGS84:** `[-67.2865, -39.0046, -50.0527, -27.3991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_2`).
[^metadata]: Metadatos de mapbiomas-pampa:political-level-2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_2/datapackage.json`).
