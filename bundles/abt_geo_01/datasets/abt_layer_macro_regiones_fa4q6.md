---
type: "Dataset"
title: "layer_macro_regiones_fa4q6"
description: "Capa vectorial abt:layer_macro_regiones_fa4q6 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/metadata.json"
    title: "Metadatos de abt:layer_macro_regiones_fa4q6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_macro_regiones_fa4q6"
    alt_label:
      - "abt:layer_macro_regiones_fa4q6"
      - "geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6779981
      sha256: "c53ccb469e6c08e9a9938dc728304fca24cb8ee5733342bbcd91bf678b40128e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21989327
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1189964
      sha256: "5a8baacbd6537f0b0f427eb973483e9444d53ecdf3aa84b21672863e93544ce8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_macro_regiones_fa4q6

Capa vectorial abt:layer_macro_regiones_fa4q6 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_macro_regiones_fa4q6`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 365
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_macro_regiones_fa4q6`).
[^metadata]: Metadatos de abt:layer_macro_regiones_fa4q6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_macro_regiones_fa4q6/datapackage.json`).
