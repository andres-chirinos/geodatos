---
type: "Dataset"
title: "indigenous_territory_without_official_recognition"
description: "Capa vectorial mapbiomas-venezuela:indigenous_territory_without_official_recognition de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:indigenous_territory_without_official_recognition en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territory_without_official_recognition"
    alt_label:
      - "mapbiomas-venezuela:indigenous_territory_without_official_recognition"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 878813
      sha256: "88aff33b1001adde1be351e4c20ba7c343ea9c6bb76d75bfcb05ad1443eb8d9d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4501138
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 252734
      sha256: "4591b5938d778690289ae312850e2359d4ca4af4e9b7052c121bfaa81c4ee40b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.9158, 0.6454, -59.7958, 11.8506]
---

# indigenous_territory_without_official_recognition

Capa vectorial mapbiomas-venezuela:indigenous_territory_without_official_recognition de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:indigenous_territory_without_official_recognition`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-72.9158, 0.6454, -59.7958, 11.8506]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_indigenous_territory_without_official_recognition`).
[^metadata]: Metadatos de mapbiomas-venezuela:indigenous_territory_without_official_recognition en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_indigenous_territory_without_official_recognition/datapackage.json`).
