---
type: "Dataset"
title: "instrument_land_use_layer_6"
description: "Capa vectorial abt:instrument_land_use_layer_6 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/metadata.json"
    title: "Metadatos de abt:instrument_land_use_layer_6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "instrument_land_use_layer_6"
    alt_label:
      - "abt:instrument_land_use_layer_6"
      - "geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1724709
      sha256: "329d1f70bcaff29fb895278b0e2d12bd1470a10158bd798bddc465610db099d0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11242271
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 443877
      sha256: "3ab119f5209cca7bf6a85187b329e0a3b88b0ff22a3a74fa52f042a67239c042"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.439206, -22.730196, -57.604395, -10.17255]
---

# instrument_land_use_layer_6

Capa vectorial abt:instrument_land_use_layer_6 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:instrument_land_use_layer_6`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6`](https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11086
- **Extensión WGS84:** `[-69.439206, -22.730196, -57.604395, -10.17255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_6`).
[^metadata]: Metadatos de abt:instrument_land_use_layer_6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_6/datapackage.json`).
