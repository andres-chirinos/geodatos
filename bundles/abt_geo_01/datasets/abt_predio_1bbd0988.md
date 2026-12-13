---
type: "Dataset"
title: "predio_1bbd0988"
description: "Capa vectorial abt:predio_1bbd0988 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1bbd0988"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1bbd0988)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/metadata.json"
    title: "Metadatos de abt:predio_1bbd0988 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_1bbd0988"
    alt_label:
      - "abt:predio_1bbd0988"
      - "geodatosbolivia_abt_geo_abt_predio_1bbd0988"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1bbd0988/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4341
      sha256: "1e01ab54e619735272d4566fd7fafb92776b9c169cdd24cb3e89cb148d0930d0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1bbd0988/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1415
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.621815, -17.271835, -64.609093, -17.270749]
---

# predio_1bbd0988

Capa vectorial abt:predio_1bbd0988 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_1bbd0988`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_1bbd0988`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1bbd0988)[^archive]
- **Fecha de archivado:** `2026-12-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.621815, -17.271835, -64.609093, -17.270749]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1bbd0988) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1bbd0988`).
[^metadata]: Metadatos de abt:predio_1bbd0988 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1bbd0988/datapackage.json`).
