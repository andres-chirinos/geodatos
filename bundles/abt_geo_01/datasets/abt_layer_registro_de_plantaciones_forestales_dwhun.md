---
type: "Dataset"
title: "layer_registro_de_plantaciones_forestales_dwhun"
description: "Capa vectorial abt:layer_registro_de_plantaciones_forestales_dwhun de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/metadata.json"
    title: "Metadatos de abt:layer_registro_de_plantaciones_forestales_dwhun en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_registro_de_plantaciones_forestales_dwhun"
    alt_label:
      - "abt:layer_registro_de_plantaciones_forestales_dwhun"
      - "geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2536164
      sha256: "2bc723cea878ddc39b303c91e9ce58edd758fe40c27441a33fcaac0b1ca0af72"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11057196
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 219956
      sha256: "cfd8babe6d1b0b1ff53c6b96e651b937fca9954ca3de4bb3a78cfaf24799b1f4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.089599, -22.492069, -58.854761, -13.680923]
---

# layer_registro_de_plantaciones_forestales_dwhun

Capa vectorial abt:layer_registro_de_plantaciones_forestales_dwhun de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_registro_de_plantaciones_forestales_dwhun`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7306
- **Extensión WGS84:** `[-69.089599, -22.492069, -58.854761, -13.680923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_registro_de_plantaciones_forestales_dwhun`).
[^metadata]: Metadatos de abt:layer_registro_de_plantaciones_forestales_dwhun en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_registro_de_plantaciones_forestales_dwhun/datapackage.json`).
