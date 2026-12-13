---
type: "Dataset"
title: "uf_2017"
description: "Capa vectorial mapbiomas-arida:uf_2017 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/metadata.json"
    title: "Metadatos de mapbiomas-arida:uf_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "uf_2017"
    alt_label:
      - "mapbiomas-arida:uf_2017"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 663537
      sha256: "f5ff15376bfe7b04b3e0c4d728d66c2cc2052479c148fcaf7688b25ac2cdd1cf"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2388984
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155954
      sha256: "85326ef8b14c4459978d12cbc473da357f75885bfde78924fb74369c88622b15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-51.0494, -22.9227, -34.7933, -1.0495]
---

# uf_2017

Capa vectorial mapbiomas-arida:uf_2017 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:uf_2017`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-51.0494, -22.9227, -34.7933, -1.0495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_uf_2017`).
[^metadata]: Metadatos de mapbiomas-arida:uf_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_uf_2017/datapackage.json`).
