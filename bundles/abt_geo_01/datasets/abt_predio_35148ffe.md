---
type: "Dataset"
title: "predio_35148ffe"
description: "Capa vectorial abt:predio_35148ffe de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_35148ffe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_35148ffe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/metadata.json"
    title: "Metadatos de abt:predio_35148ffe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_35148ffe"
    alt_label:
      - "abt:predio_35148ffe"
      - "geodatosbolivia_abt_geo_abt_predio_35148ffe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_35148ffe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7952
      sha256: "a665641768d793657e2cb6da3ae257a8dbc1e68933278b3b26318678233ea060"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_35148ffe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11448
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.583396, -17.812036, -65.57999, -17.809815]
---

# predio_35148ffe

Capa vectorial abt:predio_35148ffe de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_35148ffe`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_35148ffe`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_35148ffe)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.583396, -17.812036, -65.57999, -17.809815]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_35148ffe) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_35148ffe`).
[^metadata]: Metadatos de abt:predio_35148ffe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_35148ffe/datapackage.json`).
