---
type: "Dataset"
title: "watershed_level_1"
description: "Capa vectorial mapbiomas-uruguay:watershed_level_1 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/metadata.json"
    title: "Metadatos de mapbiomas-uruguay:watershed_level_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watershed_level_1"
    alt_label:
      - "mapbiomas-uruguay:watershed_level_1"
      - "geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 293999
      sha256: "741ad1508fe746adbd627df0dd946252a74fcd68989d3c60a708245bcbeafe5d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1152443
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 126713
      sha256: "60c4356ee6bab3cc68a8a0409e0fa79e99ef1e486c0c1af0385d5ec7a0d79eea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-58.4388, -34.9739, -53.1811, -30.0856]
---

# watershed_level_1

Capa vectorial mapbiomas-uruguay:watershed_level_1 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-uruguay:watershed_level_1`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-58.4388, -34.9739, -53.1811, -30.0856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_watershed_level_1`).
[^metadata]: Metadatos de mapbiomas-uruguay:watershed_level_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_watershed_level_1/datapackage.json`).
