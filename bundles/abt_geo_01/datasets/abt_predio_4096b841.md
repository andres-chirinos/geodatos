---
type: "Dataset"
title: "predio_4096b841"
description: "Capa vectorial abt:predio_4096b841 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4096b841"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4096b841)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/metadata.json"
    title: "Metadatos de abt:predio_4096b841 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_4096b841"
    alt_label:
      - "abt:predio_4096b841"
      - "geodatosbolivia_abt_geo_abt_predio_4096b841"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4096b841/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2514
      sha256: "455ecc41125f2473fe004cf773717850ac15ac9fd3008cd310e7aea0053d1b22"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4096b841/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1014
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.926754, -17.46062, -65.919119, -17.452698]
---

# predio_4096b841

Capa vectorial abt:predio_4096b841 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_4096b841`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_4096b841`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4096b841)[^archive]
- **Fecha de archivado:** `2026-11-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.926754, -17.46062, -65.919119, -17.452698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4096b841) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4096b841`).
[^metadata]: Metadatos de abt:predio_4096b841 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4096b841/datapackage.json`).
