---
type: "Dataset"
title: "predio_dd26d4fc"
description: "Capa vectorial abt:predio_dd26d4fc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_dd26d4fc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_dd26d4fc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/metadata.json"
    title: "Metadatos de abt:predio_dd26d4fc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_dd26d4fc"
    alt_label:
      - "abt:predio_dd26d4fc"
      - "geodatosbolivia_abt_geo_abt_predio_dd26d4fc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_dd26d4fc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17625
      sha256: "efd20b5dae968bd1a184bd3655cc837fdd9db794dcc01b18c5d43d3125fa9a6d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_dd26d4fc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43856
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.944602, -17.752586, -64.933657, -17.742067]
---

# predio_dd26d4fc

Capa vectorial abt:predio_dd26d4fc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_dd26d4fc`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_dd26d4fc`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_dd26d4fc)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.944602, -17.752586, -64.933657, -17.742067]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_dd26d4fc) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_dd26d4fc`).
[^metadata]: Metadatos de abt:predio_dd26d4fc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dd26d4fc/datapackage.json`).
