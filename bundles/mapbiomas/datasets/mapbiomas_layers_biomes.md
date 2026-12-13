---
type: "Dataset"
title: "biomes"
description: "Capa vectorial mapbiomas-layers:biomes de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_biomes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_biomes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/metadata.json"
    title: "Metadatos de mapbiomas-layers:biomes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biomes"
    alt_label:
      - "mapbiomas-layers:biomes"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_biomes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_biomes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6391921
      sha256: "3e8ee29899872db18bd48c9443f3af756a2b325d2e4a8825fd853c5a624e91ef"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_biomes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23676590
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_biomes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1306288
      sha256: "dda80b4d272c35b86c87ec88b567c493bb971a46d05150e0d50a8acd81d24ba0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9832, -33.7512, -28.8478, 5.2696]
---

# biomes

Capa vectorial mapbiomas-layers:biomes de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:biomes`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_biomes`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_biomes)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-73.9832, -33.7512, -28.8478, 5.2696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_biomes) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_biomes`).
[^metadata]: Metadatos de mapbiomas-layers:biomes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biomes/datapackage.json`).
