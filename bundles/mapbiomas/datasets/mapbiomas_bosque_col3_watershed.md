---
type: "Dataset"
title: "watershed"
description: "Capa vectorial mapbiomas-bosque-col3:watershed de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:watershed en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watershed"
    alt_label:
      - "mapbiomas-bosque-col3:watershed"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2834636
      sha256: "28c5cc4738064d880cc8c7f646d6796da409ed92ffa5bd3ff98e80b5cf141b6f"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13178346
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 865974
      sha256: "16fdaed12ecc8c70ce7fbd71215d5d615e460ffdc2eb8c723f7e94063f966690"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9838, -33.7509, -34.7937, -2.7461]
---

# watershed

Capa vectorial mapbiomas-bosque-col3:watershed de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:watershed`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69
- **Extensión WGS84:** `[-57.9838, -33.7509, -34.7937, -2.7461]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_watershed`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:watershed en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_watershed/datapackage.json`).
