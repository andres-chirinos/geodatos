---
type: "Dataset"
title: "indigenous_territories"
description: "Capa vectorial mapbiomas-bosque-col3:indigenous_territories de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:indigenous_territories en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territories"
    alt_label:
      - "mapbiomas-bosque-col3:indigenous_territories"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 872801
      sha256: "c6ec26ad9c68b349286689d182f5f61e1e9314a1b2a7e4c4634526bed9ae1d85"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8524022
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 158231
      sha256: "3131b2c5373267d9aab85f4160c483986e6b3f6739371bb19cf69da327b2a409"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9457, -31.2052, -34.9292, -2.931]
---

# indigenous_territories

Capa vectorial mapbiomas-bosque-col3:indigenous_territories de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:indigenous_territories`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 593
- **Extensión WGS84:** `[-57.9457, -31.2052, -34.9292, -2.931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_indigenous_territories`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:indigenous_territories en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_indigenous_territories/datapackage.json`).
