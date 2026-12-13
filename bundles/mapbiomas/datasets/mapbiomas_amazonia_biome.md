---
type: "Dataset"
title: "biome"
description: "Capa vectorial mapbiomas-amazonia:biome de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/metadata.json"
    title: "Metadatos de mapbiomas-amazonia:biome en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biome"
    alt_label:
      - "mapbiomas-amazonia:biome"
      - "geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4799308
      sha256: "454fa7ea7d7e0b17a1e9f55753321498b6be23a2ab84db7f22a22382494a9778"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20037371
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1675693
      sha256: "e95dfdfd4aae32cb975af55b1a5dfc305ca8b7c49735068869550ce0bbbf934e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.6172, -20.5351, -43.3993, 10.0592]
---

# biome

Capa vectorial mapbiomas-amazonia:biome de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-amazonia:biome`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-79.6172, -20.5351, -43.3993, 10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_biome`).
[^metadata]: Metadatos de mapbiomas-amazonia:biome en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_biome/datapackage.json`).
