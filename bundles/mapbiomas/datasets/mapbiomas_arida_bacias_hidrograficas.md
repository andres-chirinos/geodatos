---
type: "Dataset"
title: "bacias_hidrograficas"
description: "Capa vectorial mapbiomas-arida:bacias_hidrograficas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/metadata.json"
    title: "Metadatos de mapbiomas-arida:bacias_hidrograficas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bacias_hidrograficas"
    alt_label:
      - "mapbiomas-arida:bacias_hidrograficas"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 586437
      sha256: "c087c1339930c7847e5725e4c356bc204c6a0fb17224982e050f5de0006fcef6"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2235341
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217180
      sha256: "66176804b156c149e509f50d044cf09facfafed2a0390e367f0627dff6b0032e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-53.1429, -24.0058, -34.7932, -0.5346]
---

# bacias_hidrograficas

Capa vectorial mapbiomas-arida:bacias_hidrograficas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:bacias_hidrograficas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-53.1429, -24.0058, -34.7932, -0.5346]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_bacias_hidrograficas`).
[^metadata]: Metadatos de mapbiomas-arida:bacias_hidrograficas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_bacias_hidrograficas/datapackage.json`).
