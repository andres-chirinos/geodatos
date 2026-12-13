---
type: "Dataset"
title: "layer_areas_quemadas_2015_lptbo"
description: "Capa vectorial abt:layer_areas_quemadas_2015_lptbo de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/metadata.json"
    title: "Metadatos de abt:layer_areas_quemadas_2015_lptbo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_quemadas_2015_lptbo"
    alt_label:
      - "abt:layer_areas_quemadas_2015_lptbo"
      - "geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121902659
      sha256: "e466dcab925bbee6b85fac0f52dd6fbcb5daac012a9f77ceea19bbbabb046bcb"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 343225984
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21161701
      sha256: "ec4e4195701a0618b2bcec3066e00653678d729ae7b90b8dd4213d32b49088e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.559202, -22.835958, -57.540282, -9.692539]
---

# layer_areas_quemadas_2015_lptbo

Capa vectorial abt:layer_areas_quemadas_2015_lptbo de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_quemadas_2015_lptbo`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1382
- **Extensión WGS84:** `[-69.559202, -22.835958, -57.540282, -9.692539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2015_lptbo`).
[^metadata]: Metadatos de abt:layer_areas_quemadas_2015_lptbo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2015_lptbo/datapackage.json`).
