---
type: "Dataset"
title: "phytogeographic"
description: "Capa vectorial mapbiomas-pampa:phytogeographic de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/metadata.json"
    title: "Metadatos de mapbiomas-pampa:phytogeographic en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phytogeographic"
    alt_label:
      - "mapbiomas-pampa:phytogeographic"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 770592
      sha256: "7c28ead7094b7a41fb9cd0af31bb76cfdb15cc0c4144d90d27a3a232f5941eb4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5965316
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 227053
      sha256: "a69113b32e0a92ef9c4334c1ecdcfd25d1ba391c1b074be609440cfb02475544"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2853, -39.0046, -50.0515, -27.3991]
---

# phytogeographic

Capa vectorial mapbiomas-pampa:phytogeographic de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:phytogeographic`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.2853, -39.0046, -50.0515, -27.3991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_phytogeographic`).
[^metadata]: Metadatos de mapbiomas-pampa:phytogeographic en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_phytogeographic/datapackage.json`).
