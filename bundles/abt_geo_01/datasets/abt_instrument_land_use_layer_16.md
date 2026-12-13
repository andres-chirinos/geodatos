---
type: "Dataset"
title: "instrument_land_use_layer_16"
description: "Capa vectorial abt:instrument_land_use_layer_16 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/metadata.json"
    title: "Metadatos de abt:instrument_land_use_layer_16 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "instrument_land_use_layer_16"
    alt_label:
      - "abt:instrument_land_use_layer_16"
      - "geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2548171
      sha256: "6229eab1f3ed9783f12066a162cced51da22bf2417006a4f38088f9c653c67b2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12947341
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221013
      sha256: "b3e7d96a34b4be9cc81574bed3ab06d460d08a26e33e8e2379120cd059b288fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.089599, -22.492069, -58.854761, -13.680923]
---

# instrument_land_use_layer_16

Capa vectorial abt:instrument_land_use_layer_16 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:instrument_land_use_layer_16`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16`](https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7231
- **Extensión WGS84:** `[-69.089599, -22.492069, -58.854761, -13.680923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_16`).
[^metadata]: Metadatos de abt:instrument_land_use_layer_16 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_16/datapackage.json`).
