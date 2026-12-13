---
type: "Dataset"
title: "instrument_land_use_layer_8"
description: "Capa vectorial abt:instrument_land_use_layer_8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/metadata.json"
    title: "Metadatos de abt:instrument_land_use_layer_8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "instrument_land_use_layer_8"
    alt_label:
      - "abt:instrument_land_use_layer_8"
      - "geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1481978
      sha256: "1faf911e2f20a0ae59f627dc3d7bf0a7d4fef43865688eeb49ee54b7c039c399"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3248565
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88330
      sha256: "359aba921bbb88d6d0dc51ac80d0afc25341622d813c8642b7c8f841b9212852"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.35486, -22.16486, -59.38269, -10.158414]
---

# instrument_land_use_layer_8

Capa vectorial abt:instrument_land_use_layer_8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:instrument_land_use_layer_8`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8`](https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.35486, -22.16486, -59.38269, -10.158414]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_8`).
[^metadata]: Metadatos de abt:instrument_land_use_layer_8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_8/datapackage.json`).
