---
type: "Dataset"
title: "predio_1a31c83a"
description: "Capa vectorial abt:predio_1a31c83a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1a31c83a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1a31c83a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/metadata.json"
    title: "Metadatos de abt:predio_1a31c83a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_1a31c83a"
    alt_label:
      - "abt:predio_1a31c83a"
      - "geodatosbolivia_abt_geo_abt_predio_1a31c83a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1a31c83a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4599
      sha256: "85f356861de512ca1bf57a5f2003a9b9c7a977910d460e73584389d4a31336c5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1a31c83a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1038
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.357887, -16.801713, -65.354717, -16.80051]
---

# predio_1a31c83a

Capa vectorial abt:predio_1a31c83a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_1a31c83a`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_1a31c83a`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1a31c83a)[^archive]
- **Fecha de archivado:** `2026-11-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.357887, -16.801713, -65.354717, -16.80051]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1a31c83a) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1a31c83a`).
[^metadata]: Metadatos de abt:predio_1a31c83a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a31c83a/datapackage.json`).
