---
type: "Dataset"
title: "officially_recognized_indigenous_territory"
description: "Capa vectorial mapbiomas-venezuela:officially_recognized_indigenous_territory de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:officially_recognized_indigenous_territory en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "officially_recognized_indigenous_territory"
    alt_label:
      - "mapbiomas-venezuela:officially_recognized_indigenous_territory"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71258
      sha256: "aea7b18fa9585ebeb1c90f5379166310f35ec351b8242b5bb45d61d845fe89dd"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 273584
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43059
      sha256: "930fcd3716da67a75b228df2b3524e01db7d762ed2f7c134b9444a29e3cb88ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.3665, 4.0754, -60.5481, 10.5379]
---

# officially_recognized_indigenous_territory

Capa vectorial mapbiomas-venezuela:officially_recognized_indigenous_territory de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:officially_recognized_indigenous_territory`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-73.3665, 4.0754, -60.5481, 10.5379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_officially_recognized_indigenous_territory`).
[^metadata]: Metadatos de mapbiomas-venezuela:officially_recognized_indigenous_territory en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_officially_recognized_indigenous_territory/datapackage.json`).
