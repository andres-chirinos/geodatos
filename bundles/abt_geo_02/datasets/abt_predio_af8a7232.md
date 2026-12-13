---
type: "Dataset"
title: "predio_af8a7232"
description: "Capa vectorial abt:predio_af8a7232 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_af8a7232"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_af8a7232)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/metadata.json"
    title: "Metadatos de abt:predio_af8a7232 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_af8a7232"
    alt_label:
      - "abt:predio_af8a7232"
      - "geodatosbolivia_abt_geo_abt_predio_af8a7232"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_af8a7232/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1753
      sha256: "877271969726d97b507eaa7d3668c717d56aec3208a6de54cbd180a5dd2653d4"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_af8a7232/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 518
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.845252, -17.114093, -64.839943, -17.111446]
---

# predio_af8a7232

Capa vectorial abt:predio_af8a7232 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_af8a7232`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_af8a7232`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_af8a7232)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.845252, -17.114093, -64.839943, -17.111446]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_af8a7232) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_af8a7232`).
[^metadata]: Metadatos de abt:predio_af8a7232 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_af8a7232/datapackage.json`).
