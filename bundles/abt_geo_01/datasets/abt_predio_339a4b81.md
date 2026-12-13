---
type: "Dataset"
title: "predio_339a4b81"
description: "Capa vectorial abt:predio_339a4b81 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_339a4b81"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_339a4b81)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/metadata.json"
    title: "Metadatos de abt:predio_339a4b81 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_339a4b81"
    alt_label:
      - "abt:predio_339a4b81"
      - "geodatosbolivia_abt_geo_abt_predio_339a4b81"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_339a4b81/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8987
      sha256: "fa6c56a2b3897865428d7610b866cfd5abe8b0e4b73ba95cb51ea611cb2587fa"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_339a4b81/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2266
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.309142, -17.568278, -65.301934, -17.562914]
---

# predio_339a4b81

Capa vectorial abt:predio_339a4b81 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_339a4b81`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_339a4b81`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_339a4b81)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.309142, -17.568278, -65.301934, -17.562914]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_339a4b81) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_339a4b81`).
[^metadata]: Metadatos de abt:predio_339a4b81 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_339a4b81/datapackage.json`).
