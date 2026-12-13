---
type: "Dataset"
title: "layer_areas_deforestadas_2017_0782e"
description: "Capa vectorial abt:layer_areas_deforestadas_2017_0782e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/metadata.json"
    title: "Metadatos de abt:layer_areas_deforestadas_2017_0782e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_deforestadas_2017_0782e"
    alt_label:
      - "abt:layer_areas_deforestadas_2017_0782e"
      - "geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15387244
      sha256: "f9e5e98b755945af53e770b6de74845ca29b9aeaa05ead9ecc6faf03ba9b4ee5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48279630
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3191077
      sha256: "97120b86ce779cf7ab1e35e4ebd62ff1f30b001744142ffd8c2cb1e8e893c0d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.568068, -22.72781, -57.684935, -9.842489]
---

# layer_areas_deforestadas_2017_0782e

Capa vectorial abt:layer_areas_deforestadas_2017_0782e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_deforestadas_2017_0782e`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 383
- **Extensión WGS84:** `[-69.568068, -22.72781, -57.684935, -9.842489]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2017_0782e`).
[^metadata]: Metadatos de abt:layer_areas_deforestadas_2017_0782e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2017_0782e/datapackage.json`).
