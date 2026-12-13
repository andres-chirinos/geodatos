---
type: "Dataset"
title: "layer_areas_quemadas_2021_2q64m"
description: "Capa vectorial abt:layer_areas_quemadas_2021_2q64m de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/metadata.json"
    title: "Metadatos de abt:layer_areas_quemadas_2021_2q64m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_quemadas_2021_2q64m"
    alt_label:
      - "abt:layer_areas_quemadas_2021_2q64m"
      - "geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78752256
      sha256: "e7e01da012cc621a9dd5341d19140a0897cf38a2481cbfd60b3bc52cfe817f29"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 417256611
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28407792
      sha256: "470adc3d0c846b9f2c9dc960eeabe4bcb13dd968a0887976aa737839aa7138b9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.563559, -22.868592, -57.62602, -9.692103]
---

# layer_areas_quemadas_2021_2q64m

Capa vectorial abt:layer_areas_quemadas_2021_2q64m de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_quemadas_2021_2q64m`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33634
- **Extensión WGS84:** `[-69.563559, -22.868592, -57.62602, -9.692103]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2021_2q64m`).
[^metadata]: Metadatos de abt:layer_areas_quemadas_2021_2q64m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2021_2q64m/datapackage.json`).
