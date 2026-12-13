---
type: "Dataset"
title: "ecozone"
description: "Capa vectorial mapbiomas-peru:ecozone de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/metadata.json"
    title: "Metadatos de mapbiomas-peru:ecozone en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecozone"
    alt_label:
      - "mapbiomas-peru:ecozone"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7001078
      sha256: "1b52e225848833ea2284ab693dc15621386fd2c4620bcc3416e7f31cfc5e9c87"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38084028
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3068090
      sha256: "b2f50cfa0a4ee4422cfc7bf1dd77faf0b271bcd6e7d84f8985562758a8e82b19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.3285, -18.3506, -68.652, -0.0388]
---

# ecozone

Capa vectorial mapbiomas-peru:ecozone de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:ecozone`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-81.3285, -18.3506, -68.652, -0.0388]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_ecozone`).
[^metadata]: Metadatos de mapbiomas-peru:ecozone en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_ecozone/datapackage.json`).
