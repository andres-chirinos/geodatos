---
type: "Dataset"
title: "management_plan_federal"
description: "Capa vectorial mapbiomas-layers:management_plan_federal de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/metadata.json"
    title: "Metadatos de mapbiomas-layers:management_plan_federal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "management_plan_federal"
    alt_label:
      - "mapbiomas-layers:management_plan_federal"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 501696
      sha256: "ff62d332d42fa0d27031f69a69ab6f57cf9c84baba76a4165d2a5f081439b78f"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3751343
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 188624
      sha256: "13821913a3eff01c99099225deaa9e06667168b22e5aeaeb54d0acf53861593b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-43.7687, -14.9335, -35.2766, -3.1309]
---

# management_plan_federal

Capa vectorial mapbiomas-layers:management_plan_federal de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:management_plan_federal`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1589
- **Extensión WGS84:** `[-43.7687, -14.9335, -35.2766, -3.1309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_management_plan_federal`).
[^metadata]: Metadatos de mapbiomas-layers:management_plan_federal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_management_plan_federal/datapackage.json`).
