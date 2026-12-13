---
type: "Dataset"
title: "pampa-limit"
description: "Capa vectorial mapbiomas-pampa:pampa-limit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/metadata.json"
    title: "Metadatos de mapbiomas-pampa:pampa-limit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pampa-limit"
    alt_label:
      - "mapbiomas-pampa:pampa-limit"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 776943
      sha256: "914031395ea2aa3bd9003fdc2e9c7f41d199bee5bbdaa7cc22e5a4f8825ebf29"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6619999
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 178216
      sha256: "bae53c8ed09a403b46349ee8af5c3b326eac7b407de5f54b66a9fc9346d31983"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0046, -50.0527, -27.3991]
---

# pampa-limit

Capa vectorial mapbiomas-pampa:pampa-limit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:pampa-limit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.2865, -39.0046, -50.0527, -27.3991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_pampa_limit`).
[^metadata]: Metadatos de mapbiomas-pampa:pampa-limit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_pampa_limit/datapackage.json`).
