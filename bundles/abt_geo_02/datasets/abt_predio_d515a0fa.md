---
type: "Dataset"
title: "predio_d515a0fa"
description: "Capa vectorial abt:predio_d515a0fa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d515a0fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d515a0fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/metadata.json"
    title: "Metadatos de abt:predio_d515a0fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_d515a0fa"
    alt_label:
      - "abt:predio_d515a0fa"
      - "geodatosbolivia_abt_geo_abt_predio_d515a0fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d515a0fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13089
      sha256: "744f060c7a0a475e2fa2c95c96edf6044647cd5c99c3d3f4df496f34b62ad6c9"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d515a0fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18441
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.713051, -17.705485, -65.693936, -17.683655]
---

# predio_d515a0fa

Capa vectorial abt:predio_d515a0fa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_d515a0fa`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_d515a0fa`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d515a0fa)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.713051, -17.705485, -65.693936, -17.683655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d515a0fa) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d515a0fa`).
[^metadata]: Metadatos de abt:predio_d515a0fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d515a0fa/datapackage.json`).
