---
type: "Dataset"
title: "layer_reservas_forestales_mkxmfg"
description: "Capa vectorial abt:layer_reservas_forestales_mkxmfg de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/metadata.json"
    title: "Metadatos de abt:layer_reservas_forestales_mkxmfg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_reservas_forestales_mkxmfg"
    alt_label:
      - "abt:layer_reservas_forestales_mkxmfg"
      - "geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 919102
      sha256: "08027c465b956e03707899becf81c36416770628ffedbc4165b3e503d4d8ea97"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2819078
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155480
      sha256: "0ed43e5ae21661fe3bc3a065a1fb07c1072325c010b5e432953e6f0ddb0531cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06731, -22.630181, -60.639638, -11.851743]
---

# layer_reservas_forestales_mkxmfg

Capa vectorial abt:layer_reservas_forestales_mkxmfg de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_reservas_forestales_mkxmfg`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.06731, -22.630181, -60.639638, -11.851743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_reservas_forestales_mkxmfg`).
[^metadata]: Metadatos de abt:layer_reservas_forestales_mkxmfg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_reservas_forestales_mkxmfg/datapackage.json`).
