---
type: "Dataset"
title: "geoparks"
description: "Capa vectorial mapbiomas-layers:geoparks de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/metadata.json"
    title: "Metadatos de mapbiomas-layers:geoparks en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "geoparks"
    alt_label:
      - "mapbiomas-layers:geoparks"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41632
      sha256: "d9990350e554816291346c924a75bdd9036cc50cab3899a8ee7c4c42ce86b823"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 142556
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23946
      sha256: "8f57909504ec2a30470f5a96c05b1791db3a07164b80b5a3f3545dbc01f57ea6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-50.3674, -29.4443, -36.2248, -5.8319]
---

# geoparks

Capa vectorial mapbiomas-layers:geoparks de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:geoparks`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-50.3674, -29.4443, -36.2248, -5.8319]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_geoparks`).
[^metadata]: Metadatos de mapbiomas-layers:geoparks en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_geoparks/datapackage.json`).
