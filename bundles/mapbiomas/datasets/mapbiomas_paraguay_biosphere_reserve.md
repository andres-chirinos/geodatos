---
type: "Dataset"
title: "biosphere_reserve"
description: "Capa vectorial mapbiomas-paraguay:biosphere_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:biosphere_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biosphere_reserve"
    alt_label:
      - "mapbiomas-paraguay:biosphere_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28281
      sha256: "7685208bd35b036fc198687b0ca12030afba1740e705b0b45a8071e215b3fd9f"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84684
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33266
      sha256: "614382b8973af121f6582af9e55d99c5cd587dfed452c0a602e8d1edf8b2c718"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.2537, -24.5141, -54.9816, -19.2896]
---

# biosphere_reserve

Capa vectorial mapbiomas-paraguay:biosphere_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:biosphere_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-62.2537, -24.5141, -54.9816, -19.2896]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_biosphere_reserve`).
[^metadata]: Metadatos de mapbiomas-paraguay:biosphere_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_biosphere_reserve/datapackage.json`).
