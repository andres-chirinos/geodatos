---
type: "Dataset"
title: "sub_basins"
description: "Capa vectorial mapbiomas-chile:sub_basins de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/metadata.json"
    title: "Metadatos de mapbiomas-chile:sub_basins en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sub_basins"
    alt_label:
      - "mapbiomas-chile:sub_basins"
      - "geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22036649
      sha256: "0485669930a1f1361b95409b562b56d61d49c17c96715255f501bf569d6d7cdd"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 122631852
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5285028
      sha256: "c8547e3b5b05cb49c1f845146a1bc66a83f2489345b5e6fafe09cbbe473a5e2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.7232, -56.5378, -66.4156, -17.4984]
---

# sub_basins

Capa vectorial mapbiomas-chile:sub_basins de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-chile:sub_basins`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 461
- **Extensión WGS84:** `[-75.7232, -56.5378, -66.4156, -17.4984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chile_sub_basins`).
[^metadata]: Metadatos de mapbiomas-chile:sub_basins en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chile_sub_basins/datapackage.json`).
