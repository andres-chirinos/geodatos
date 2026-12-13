---
type: "Dataset"
title: "land_reserve"
description: "Capa vectorial mapbiomas-peru:land_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/metadata.json"
    title: "Metadatos de mapbiomas-peru:land_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "land_reserve"
    alt_label:
      - "mapbiomas-peru:land_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41869
      sha256: "1b736bb8e3b6c26789adbc51c3f928970cfaebf3219ea87ae297d856b1b72bf8"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 162844
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32980
      sha256: "a69d5fe57419a3bba817d42f534cee9caaacfeae5db496ba9aaaeb6e2ce5b845"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.7936, -12.3023, -70.4372, -10.9339]
---

# land_reserve

Capa vectorial mapbiomas-peru:land_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:land_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-72.7936, -12.3023, -70.4372, -10.9339]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_land_reserve`).
[^metadata]: Metadatos de mapbiomas-peru:land_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_land_reserve/datapackage.json`).
