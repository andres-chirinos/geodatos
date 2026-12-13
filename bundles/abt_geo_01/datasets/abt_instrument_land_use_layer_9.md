---
type: "Dataset"
title: "instrument_land_use_layer_9"
description: "Capa vectorial abt:instrument_land_use_layer_9 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/metadata.json"
    title: "Metadatos de abt:instrument_land_use_layer_9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "instrument_land_use_layer_9"
    alt_label:
      - "abt:instrument_land_use_layer_9"
      - "geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 739980
      sha256: "c8ce0d3f41160b4950a033647ba140d151443fe7dd396a140e75e21c68d46af2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1543963
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50294
      sha256: "41828bc3520da9711ae0283b81869dc5b4e427e720c54d9f6f7226241ba25240"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.155606, -21.882547, -59.102066, -10.640756]
---

# instrument_land_use_layer_9

Capa vectorial abt:instrument_land_use_layer_9 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:instrument_land_use_layer_9`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9`](https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-69.155606, -21.882547, -59.102066, -10.640756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_instrument_land_use_layer_9`).
[^metadata]: Metadatos de abt:instrument_land_use_layer_9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_instrument_land_use_layer_9/datapackage.json`).
