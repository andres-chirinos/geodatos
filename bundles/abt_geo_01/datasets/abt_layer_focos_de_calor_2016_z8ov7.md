---
type: "Dataset"
title: "layer_focos_de_calor_2016_z8ov7"
description: "Capa vectorial abt:layer_focos_de_calor_2016_z8ov7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/metadata.json"
    title: "Metadatos de abt:layer_focos_de_calor_2016_z8ov7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_focos_de_calor_2016_z8ov7"
    alt_label:
      - "abt:layer_focos_de_calor_2016_z8ov7"
      - "geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15580240
      sha256: "6f5cac62ad22e1283479c9d5028d4598a7aecd53f9a0f2403fabe395a5c7beed"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290161237
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7970709
      sha256: "3a916b3e56fc07383b95d3b0410d00d82c3702c0949e156ccdce482a641d09c1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56, -22.86344, -57.53, -9.71389]
---

# layer_focos_de_calor_2016_z8ov7

Capa vectorial abt:layer_focos_de_calor_2016_z8ov7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_focos_de_calor_2016_z8ov7`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 492213
- **Extensión WGS84:** `[-69.56, -22.86344, -57.53, -9.71389]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2016_z8ov7`).
[^metadata]: Metadatos de abt:layer_focos_de_calor_2016_z8ov7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2016_z8ov7/datapackage.json`).
