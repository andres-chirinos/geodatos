---
type: "Dataset"
title: "layer_areas_quemadas_2016_3wm35"
description: "Capa vectorial abt:layer_areas_quemadas_2016_3wm35 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/metadata.json"
    title: "Metadatos de abt:layer_areas_quemadas_2016_3wm35 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_quemadas_2016_3wm35"
    alt_label:
      - "abt:layer_areas_quemadas_2016_3wm35"
      - "geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37940472
      sha256: "8dae09cd6df5fc43b0bebfa62f7c5d8011d4195fc27e4ca01434b7763f2be76d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 375428495
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33202491
      sha256: "8b5947f59c697b3ea338638040c17aed5b94f0e4f9528de3fe2fe98f6147e3f3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.565707, -22.847106, -57.549241, -9.716501]
---

# layer_areas_quemadas_2016_3wm35

Capa vectorial abt:layer_areas_quemadas_2016_3wm35 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_quemadas_2016_3wm35`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 241083
- **Extensión WGS84:** `[-69.565707, -22.847106, -57.549241, -9.716501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2016_3wm35`).
[^metadata]: Metadatos de abt:layer_areas_quemadas_2016_3wm35 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2016_3wm35/datapackage.json`).
