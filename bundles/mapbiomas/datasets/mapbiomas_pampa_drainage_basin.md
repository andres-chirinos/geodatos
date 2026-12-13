---
type: "Dataset"
title: "drainage-basin"
description: "Capa vectorial mapbiomas-pampa:drainage-basin de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/metadata.json"
    title: "Metadatos de mapbiomas-pampa:drainage-basin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "drainage-basin"
    alt_label:
      - "mapbiomas-pampa:drainage-basin"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1264663
      sha256: "43ca3823649dc72af83be6e058e7c87d7732bbe38df40caee35bdfb154b231e1"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8133282
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 525430
      sha256: "73c36df87ded05b705be64d3bd90f8bc4331c4346b79b476376bae28f50c2f98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0046, -50.0527, -27.3991]
---

# drainage-basin

Capa vectorial mapbiomas-pampa:drainage-basin de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:drainage-basin`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-67.2865, -39.0046, -50.0527, -27.3991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_drainage_basin`).
[^metadata]: Metadatos de mapbiomas-pampa:drainage-basin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_drainage_basin/datapackage.json`).
