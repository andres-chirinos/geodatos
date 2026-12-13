---
type: "Dataset"
title: "predio_2c9a2cd1"
description: "Capa vectorial abt:predio_2c9a2cd1 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2c9a2cd1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2c9a2cd1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/metadata.json"
    title: "Metadatos de abt:predio_2c9a2cd1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_2c9a2cd1"
    alt_label:
      - "abt:predio_2c9a2cd1"
      - "geodatosbolivia_abt_geo_abt_predio_2c9a2cd1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2c9a2cd1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3461
      sha256: "d539789c408776845a486794fd16231e10813c89a98af36d8e8e877536eda1fd"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2c9a2cd1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3715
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.376803, -17.584189, -65.374416, -17.580326]
---

# predio_2c9a2cd1

Capa vectorial abt:predio_2c9a2cd1 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_2c9a2cd1`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_2c9a2cd1`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2c9a2cd1)[^archive]
- **Fecha de archivado:** `2026-12-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.376803, -17.584189, -65.374416, -17.580326]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2c9a2cd1) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2c9a2cd1`).
[^metadata]: Metadatos de abt:predio_2c9a2cd1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2c9a2cd1/datapackage.json`).
