---
type: "Dataset"
title: "states-static-layer"
description: "Capa vectorial mapbiomas-arida:states-static-layer de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/metadata.json"
    title: "Metadatos de mapbiomas-arida:states-static-layer en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "states-static-layer"
    alt_label:
      - "mapbiomas-arida:states-static-layer"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2903725
      sha256: "605da57534715cbb4d7b2b77c376f1251106077271e13ee96fcd316adfd8a1b4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14901378
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452578
      sha256: "796a35a153387aec31b1f6ad715eb522013792f1a4151c5b4d3ff002cc98e566"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9904, -33.7512, -28.8476, 5.2718]
---

# states-static-layer

Capa vectorial mapbiomas-arida:states-static-layer de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:states-static-layer`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-73.9904, -33.7512, -28.8476, 5.2718]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_states_static_layer`).
[^metadata]: Metadatos de mapbiomas-arida:states-static-layer en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_states_static_layer/datapackage.json`).
