---
type: "Dataset"
title: "semiarid"
description: "Capa vectorial mapbiomas-brasil:semiarid de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/metadata.json"
    title: "Metadatos de mapbiomas-brasil:semiarid en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "semiarid"
    alt_label:
      - "mapbiomas-brasil:semiarid"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 549092
      sha256: "f7b1711674f885b1b6bbdba87c0eddc02db0b3cae812889152e602e48bf30e10"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1994739
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103602
      sha256: "aadc4fe8612d7d44e9cfa9db0604e6d3eaf4d66cebdf419243b69de95a2ccdc6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-46.6171, -17.9952, -35.2635, -2.684]
---

# semiarid

Capa vectorial mapbiomas-brasil:semiarid de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:semiarid`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-46.6171, -17.9952, -35.2635, -2.684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_semiarid`).
[^metadata]: Metadatos de mapbiomas-brasil:semiarid en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_semiarid/datapackage.json`).
