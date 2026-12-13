---
type: "Dataset"
title: "munic_2017"
description: "Capa vectorial mapbiomas-arida:munic_2017 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/metadata.json"
    title: "Metadatos de mapbiomas-arida:munic_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "munic_2017"
    alt_label:
      - "mapbiomas-arida:munic_2017"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7656047
      sha256: "065f0d0db1ce8db9032e5e3c09aa412fb5547493b212082528624e2d58290722"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35253627
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3439069
      sha256: "496588e1593b6fcc1a3107e8aefff33014a5c9663fe7221e1c216c8ee04d048b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-51.0494, -22.9227, -28.8478, -1.0495]
---

# munic_2017

Capa vectorial mapbiomas-arida:munic_2017 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:munic_2017`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2725
- **Extensión WGS84:** `[-51.0494, -22.9227, -28.8478, -1.0495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_munic_2017`).
[^metadata]: Metadatos de mapbiomas-arida:munic_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_munic_2017/datapackage.json`).
