---
type: "Dataset"
title: "indigenous-land"
description: "Capa vectorial mapbiomas-pampa:indigenous-land de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/metadata.json"
    title: "Metadatos de mapbiomas-pampa:indigenous-land en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous-land"
    alt_label:
      - "mapbiomas-pampa:indigenous-land"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10887
      sha256: "34d157a9379f5174b4af3db2de3a4769fafa20ed88d7e47eb027fffaafd79999"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36813
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20246
      sha256: "c36c26cec604dbf0df87045e9b200ff8375e6fb54994897baa37374b839a46b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-53.2133, -31.2049, -50.1487, -29.8578]
---

# indigenous-land

Capa vectorial mapbiomas-pampa:indigenous-land de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:indigenous-land`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-53.2133, -31.2049, -50.1487, -29.8578]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_indigenous_land`).
[^metadata]: Metadatos de mapbiomas-pampa:indigenous-land en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_indigenous_land/datapackage.json`).
