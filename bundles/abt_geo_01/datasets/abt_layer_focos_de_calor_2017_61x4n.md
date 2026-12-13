---
type: "Dataset"
title: "layer_focos_de_calor_2017_61x4n"
description: "Capa vectorial abt:layer_focos_de_calor_2017_61x4n de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/metadata.json"
    title: "Metadatos de abt:layer_focos_de_calor_2017_61x4n en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_focos_de_calor_2017_61x4n"
    alt_label:
      - "abt:layer_focos_de_calor_2017_61x4n"
      - "geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15579887
      sha256: "dcd1b2259adf0c678f96c2da0b84ae2b025004ed2fb2101dc76fcfe7d4320a3e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290160998
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7971388
      sha256: "43d110c89a928f8bb9ecff9a699899d54c510a0bf2a301654cdc6a7823bb386e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56, -22.86344, -57.53, -9.71389]
---

# layer_focos_de_calor_2017_61x4n

Capa vectorial abt:layer_focos_de_calor_2017_61x4n de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_focos_de_calor_2017_61x4n`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 492213
- **Extensión WGS84:** `[-69.56, -22.86344, -57.53, -9.71389]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2017_61x4n`).
[^metadata]: Metadatos de abt:layer_focos_de_calor_2017_61x4n en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2017_61x4n/datapackage.json`).
