---
type: "Dataset"
title: "country"
description: "Capa vectorial mapbiomas-bosque-col3:country de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:country en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "country"
    alt_label:
      - "mapbiomas-bosque-col3:country"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2986198
      sha256: "4435a86a5b3b9454be788a75a6c0e87cb91ab419e236b3b76330a8439b8c249a"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16336353
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 704429
      sha256: "4b28ce74702e9f1f86b8f79345e4d6e0ac7ab2917980e3a699316f329f4a4038"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9838, -33.7512, -34.7937, -2.7499]
---

# country

Capa vectorial mapbiomas-bosque-col3:country de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:country`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-57.9838, -33.7512, -34.7937, -2.7499]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_country`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:country en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_country/datapackage.json`).
