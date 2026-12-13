---
type: "Dataset"
title: "state"
description: "Capa vectorial mapbiomas-brasil:state de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_state"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_state)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/metadata.json"
    title: "Metadatos de mapbiomas-brasil:state en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "state"
    alt_label:
      - "mapbiomas-brasil:state"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_state"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_state/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4248530
      sha256: "7975a4a192abd6c96f36779185a548055a11e4c740fd529726d1a0d639ee1b51"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_state/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22192839
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_state/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 776382
      sha256: "37e813abe343aaef208e8d469adae0343aa54014b0300a82c7ec8ae58574423e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9904, -33.7512, -28.8476, 5.2718]
---

# state

Capa vectorial mapbiomas-brasil:state de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:state`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_state`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_state)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-73.9904, -33.7512, -28.8476, 5.2718]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_state) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_state`).
[^metadata]: Metadatos de mapbiomas-brasil:state en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state/datapackage.json`).
