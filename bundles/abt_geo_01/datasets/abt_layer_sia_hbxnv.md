---
type: "Dataset"
title: "layer_sia_hbxnv"
description: "Capa vectorial abt:layer_sia_hbxnv de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_sia_hbxnv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_sia_hbxnv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/metadata.json"
    title: "Metadatos de abt:layer_sia_hbxnv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sia_hbxnv"
    alt_label:
      - "abt:layer_sia_hbxnv"
      - "geodatosbolivia_abt_geo_abt_layer_sia_hbxnv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_sia_hbxnv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1372647
      sha256: "9de15c75cccfc41bc99758a770a677cf860a4bffa896bcd7c40e165ed37788dc"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_sia_hbxnv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3052298
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_sia_hbxnv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 259145
      sha256: "2c47539733cf8127ff9c176ebaa5fcc866f2bbe972d691537c46de3cf1506820"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.058016, -20.445438, -57.632491, -10.43154]
---

# layer_sia_hbxnv

Capa vectorial abt:layer_sia_hbxnv de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_sia_hbxnv`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_sia_hbxnv`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_sia_hbxnv)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-69.058016, -20.445438, -57.632491, -10.43154]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_sia_hbxnv) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_sia_hbxnv`).
[^metadata]: Metadatos de abt:layer_sia_hbxnv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_sia_hbxnv/datapackage.json`).
