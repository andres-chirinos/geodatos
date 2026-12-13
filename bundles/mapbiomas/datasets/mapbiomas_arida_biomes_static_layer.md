---
type: "Dataset"
title: "biomes-static-layer"
description: "Capa vectorial mapbiomas-arida:biomes-static-layer de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/metadata.json"
    title: "Metadatos de mapbiomas-arida:biomes-static-layer en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biomes-static-layer"
    alt_label:
      - "mapbiomas-arida:biomes-static-layer"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6299020
      sha256: "600329a93f41d37a94a7bed7580dd678c64bea93e7c0ca2efe6496d31129e3ab"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23677115
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8496603
      sha256: "3d4c8c54e5c50942c464a1b1e85c021a64f0c31b5dee43a6c29ce6b6d0ba5f2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9832, -33.7512, -28.8478, 5.2696]
---

# biomes-static-layer

Capa vectorial mapbiomas-arida:biomes-static-layer de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:biomes-static-layer`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-73.9832, -33.7512, -28.8478, 5.2696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_biomes_static_layer`).
[^metadata]: Metadatos de mapbiomas-arida:biomes-static-layer en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_biomes_static_layer/datapackage.json`).
