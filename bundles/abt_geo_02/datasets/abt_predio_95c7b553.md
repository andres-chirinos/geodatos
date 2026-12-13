---
type: "Dataset"
title: "predio_95c7b553"
description: "Capa vectorial abt:predio_95c7b553 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_95c7b553"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_95c7b553)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/metadata.json"
    title: "Metadatos de abt:predio_95c7b553 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_95c7b553"
    alt_label:
      - "abt:predio_95c7b553"
      - "geodatosbolivia_abt_geo_abt_predio_95c7b553"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_95c7b553/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8620
      sha256: "add796d05fbc1dcfb45c4b795ee8c804692e90a41320de7a1d95b449b6852709"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_95c7b553/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5615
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.349846, -17.537075, -65.339588, -17.526853]
---

# predio_95c7b553

Capa vectorial abt:predio_95c7b553 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_95c7b553`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_95c7b553`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_95c7b553)[^archive]
- **Fecha de archivado:** `2026-11-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.349846, -17.537075, -65.339588, -17.526853]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_95c7b553) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_95c7b553`).
[^metadata]: Metadatos de abt:predio_95c7b553 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_95c7b553/datapackage.json`).
