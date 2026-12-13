---
type: "Dataset"
title: "political_level_2"
description: "Capa vectorial mapbiomas-chaco:political_level_2 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/metadata.json"
    title: "Metadatos de mapbiomas-chaco:political_level_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political_level_2"
    alt_label:
      - "mapbiomas-chaco:political_level_2"
      - "geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2923405
      sha256: "4b151dce7c4bb53f08e4f9188275e711ba38cac8ee4a5a153da1087ba7dab2f8"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19990768
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1332047
      sha256: "bb03ab5187ac235644f7d04b830f713f8a8804c7c0d043ee175bcc6262315d92"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.7201, -33.8686, -55.7623, -17.5406]
---

# political_level_2

Capa vectorial mapbiomas-chaco:political_level_2 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-chaco:political_level_2`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 365
- **Extensión WGS84:** `[-67.7201, -33.8686, -55.7623, -17.5406]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_political_level_2`).
[^metadata]: Metadatos de mapbiomas-chaco:political_level_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_political_level_2/datapackage.json`).
