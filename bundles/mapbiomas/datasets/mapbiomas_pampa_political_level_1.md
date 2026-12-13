---
type: "Dataset"
title: "political-level-1"
description: "Capa vectorial mapbiomas-pampa:political-level-1 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/metadata.json"
    title: "Metadatos de mapbiomas-pampa:political-level-1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political-level-1"
    alt_label:
      - "mapbiomas-pampa:political-level-1"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1525869
      sha256: "e296baf67f474448f1744c910db880b57efca16e08045a0fc600fe9c9c0385cc"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9863817
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 453529
      sha256: "522b1b679511f005b5386829f83fa81df126fe8209e626d4a09d77ac2c4fbdf5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0046, -50.0527, -27.3991]
---

# political-level-1

Capa vectorial mapbiomas-pampa:political-level-1 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:political-level-1`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-67.2865, -39.0046, -50.0527, -27.3991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_political_level_1`).
[^metadata]: Metadatos de mapbiomas-pampa:political-level-1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_political_level_1/datapackage.json`).
