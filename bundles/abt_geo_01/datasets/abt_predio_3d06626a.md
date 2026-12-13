---
type: "Dataset"
title: "predio_3d06626a"
description: "Capa vectorial abt:predio_3d06626a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3d06626a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3d06626a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/metadata.json"
    title: "Metadatos de abt:predio_3d06626a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-18T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_3d06626a"
    alt_label:
      - "abt:predio_3d06626a"
      - "geodatosbolivia_abt_geo_abt_predio_3d06626a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3d06626a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5267
      sha256: "2161721eeb46e63a010674806194edc9a5562ffbfecda977800a356f7f5e678c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3d06626a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3994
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.687327, -17.776046, -65.679698, -17.766209]
---

# predio_3d06626a

Capa vectorial abt:predio_3d06626a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_3d06626a`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_3d06626a`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3d06626a)[^archive]
- **Fecha de archivado:** `2026-11-18`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.687327, -17.776046, -65.679698, -17.766209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3d06626a) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3d06626a`).
[^metadata]: Metadatos de abt:predio_3d06626a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3d06626a/datapackage.json`).
