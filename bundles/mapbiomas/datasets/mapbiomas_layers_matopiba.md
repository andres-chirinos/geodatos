---
type: "Dataset"
title: "matopiba"
description: "Capa vectorial mapbiomas-layers:matopiba de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/metadata.json"
    title: "Metadatos de mapbiomas-layers:matopiba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "matopiba"
    alt_label:
      - "mapbiomas-layers:matopiba"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 120882
      sha256: "fa70408f0879005cb4e40c9d86988b6b2bacf2e9f649617903c7a59a8a991d8a"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 344205
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55637
      sha256: "e027893e5c7c9c89c30b485a88873aaeca42493154ba06fffa579421eb639d60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-50.7421, -15.2647, -41.7959, -2.2194]
---

# matopiba

Capa vectorial mapbiomas-layers:matopiba de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:matopiba`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-50.7421, -15.2647, -41.7959, -2.2194]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_matopiba`).
[^metadata]: Metadatos de mapbiomas-layers:matopiba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_matopiba/datapackage.json`).
