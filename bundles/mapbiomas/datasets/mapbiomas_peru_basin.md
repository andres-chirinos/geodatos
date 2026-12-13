---
type: "Dataset"
title: "basin"
description: "Capa vectorial mapbiomas-peru:basin de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_basin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_basin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/metadata.json"
    title: "Metadatos de mapbiomas-peru:basin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "basin"
    alt_label:
      - "mapbiomas-peru:basin"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_basin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_basin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5834533
      sha256: "f0a68e75334c624e944744041dd8d471e9682ced2f10697e3af692b65acb4d45"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_basin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27307403
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_basin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1683384
      sha256: "dabf6beb548779dd1aeaa25950ac1c80ab06a516f1136a0e53cfd3ebfa51effd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.3285, -18.3506, -68.652, -0.0388]
---

# basin

Capa vectorial mapbiomas-peru:basin de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:basin`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_basin`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_basin)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 231
- **Extensión WGS84:** `[-81.3285, -18.3506, -68.652, -0.0388]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_basin) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_basin`).
[^metadata]: Metadatos de mapbiomas-peru:basin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_basin/datapackage.json`).
