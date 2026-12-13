---
type: "Dataset"
title: "parish"
description: "Capa vectorial mapbiomas-ecuador:parish de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:parish en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "parish"
    alt_label:
      - "mapbiomas-ecuador:parish"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18313943
      sha256: "36a4cc84077819e27c409fb4e8ba04e03d006d48aa5824bb4d98078ed17721fd"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 289218291
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5357302
      sha256: "5f77ae1c7a638290c178ddae5d3999bfbc84a72ffe85aca8eca1ef572263943d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-92.0092, -5.0156, -75.189, 1.6816]
---

# parish

Capa vectorial mapbiomas-ecuador:parish de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:parish`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1042
- **Extensión WGS84:** `[-92.0092, -5.0156, -75.189, 1.6816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_parish`).
[^metadata]: Metadatos de mapbiomas-ecuador:parish en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_parish/datapackage.json`).
