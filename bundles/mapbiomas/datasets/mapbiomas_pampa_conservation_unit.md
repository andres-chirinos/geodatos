---
type: "Dataset"
title: "conservation-unit"
description: "Capa vectorial mapbiomas-pampa:conservation-unit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/metadata.json"
    title: "Metadatos de mapbiomas-pampa:conservation-unit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "conservation-unit"
    alt_label:
      - "mapbiomas-pampa:conservation-unit"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 381235
      sha256: "f48a38289122abc4c0563bc0ebb69cf90f50227a260179ef25827f182900bd45"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2469829
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85931
      sha256: "8753338cf1f115b1459635e9b6a6a43fc31d9ed3302efab19d21f01aab5c88af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.555, -39.0046, -50.4246, -27.5493]
---

# conservation-unit

Capa vectorial mapbiomas-pampa:conservation-unit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:conservation-unit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-66.555, -39.0046, -50.4246, -27.5493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_conservation_unit`).
[^metadata]: Metadatos de mapbiomas-pampa:conservation-unit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_conservation_unit/datapackage.json`).
