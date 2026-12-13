---
type: "Dataset"
title: "predio_5d7ecc57"
description: "Capa vectorial abt:predio_5d7ecc57 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_5d7ecc57"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_5d7ecc57)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/metadata.json"
    title: "Metadatos de abt:predio_5d7ecc57 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_5d7ecc57"
    alt_label:
      - "abt:predio_5d7ecc57"
      - "geodatosbolivia_abt_geo_abt_predio_5d7ecc57"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_5d7ecc57/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1927
      sha256: "b68bedef5245d6b0a39d7e12af19a2000c5a88f632425cb32479e927a2d49c31"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_5d7ecc57/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1083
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.321375, -17.133543, -63.285523, -17.094367]
---

# predio_5d7ecc57

Capa vectorial abt:predio_5d7ecc57 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_5d7ecc57`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_5d7ecc57`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_5d7ecc57)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.321375, -17.133543, -63.285523, -17.094367]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_5d7ecc57) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_5d7ecc57`).
[^metadata]: Metadatos de abt:predio_5d7ecc57 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5d7ecc57/datapackage.json`).
