---
type: "Dataset"
title: "pampa_limit"
description: "Capa vectorial mapbiomas-pampa-col3:pampa_limit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/metadata.json"
    title: "Metadatos de mapbiomas-pampa-col3:pampa_limit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pampa_limit"
    alt_label:
      - "mapbiomas-pampa-col3:pampa_limit"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 473554
      sha256: "a61569c86fe2ff964866b9c2b4e473462ea7410a2e5e11864fd3ea02e5dda001"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1747933
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108741
      sha256: "8a7ce5e14b5ab4d252f1ea035669327830c0c106621e26bc560fc084c4077045"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0045, -50.0527, -27.3054]
---

# pampa_limit

Capa vectorial mapbiomas-pampa-col3:pampa_limit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa-col3:pampa_limit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.2865, -39.0045, -50.0527, -27.3054]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_pampa_limit`).
[^metadata]: Metadatos de mapbiomas-pampa-col3:pampa_limit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_pampa_limit/datapackage.json`).
