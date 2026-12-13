---
type: "Dataset"
title: "physiographic_regions"
description: "Capa vectorial mapbiomas-venezuela:physiographic_regions de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:physiographic_regions en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "physiographic_regions"
    alt_label:
      - "mapbiomas-venezuela:physiographic_regions"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9507209
      sha256: "e1d64a9d62f9bd46768f8bf015f93a0b9d7541d3ebb848033dbfb550713d8b0b"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60706683
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 15775265
      sha256: "90ef75c5587391ee8cc6872b3bbcc90e3928243e71d071b3d630736db75c53b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.3668, 0.6469, -59.7404, 15.671]
---

# physiographic_regions

Capa vectorial mapbiomas-venezuela:physiographic_regions de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:physiographic_regions`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-73.3668, 0.6469, -59.7404, 15.671]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_physiographic_regions`).
[^metadata]: Metadatos de mapbiomas-venezuela:physiographic_regions en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_physiographic_regions/datapackage.json`).
