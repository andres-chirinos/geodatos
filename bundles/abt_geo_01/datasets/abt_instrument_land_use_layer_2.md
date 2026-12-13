---
type: "Dataset"
title: "instrument_land_use_layer_2"
description: "Capa vectorial abt:instrument_land_use_layer_2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/metadata.json"
    title: "Metadatos de abt:instrument_land_use_layer_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "instrument_land_use_layer_2"
    alt_label:
      - "abt:instrument_land_use_layer_2"
      - "geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5703395
      sha256: "724033f784d124ef2d8918930965ae5d741855e18fe91ea9d72fddc7c41efc7d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20903284
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1319260
      sha256: "20c2f4ebc701e6f3cf3a782e6e2b8ab5b8dcc6831da4cb9eaa4a97a52fc599ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -22.483456, -57.55972, -9.836915]
---

# instrument_land_use_layer_2

Capa vectorial abt:instrument_land_use_layer_2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:instrument_land_use_layer_2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8172
- **Extensión WGS84:** `[-69.567822, -22.483456, -57.55972, -9.836915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_2`).
[^metadata]: Metadatos de abt:instrument_land_use_layer_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_2/datapackage.json`).
