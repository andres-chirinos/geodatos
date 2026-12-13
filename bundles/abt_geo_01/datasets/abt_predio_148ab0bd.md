---
type: "Dataset"
title: "predio_148ab0bd"
description: "Capa vectorial abt:predio_148ab0bd de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_148ab0bd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_148ab0bd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/metadata.json"
    title: "Metadatos de abt:predio_148ab0bd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_148ab0bd"
    alt_label:
      - "abt:predio_148ab0bd"
      - "geodatosbolivia_abt_geo_abt_predio_148ab0bd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_148ab0bd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1755
      sha256: "bcb2e510981addf9c7610996dff19c450f5cdf66ba44958c50be2efbb4de70a5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_148ab0bd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 519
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.882558, -16.952302, -64.880802, -16.951141]
---

# predio_148ab0bd

Capa vectorial abt:predio_148ab0bd de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_148ab0bd`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_148ab0bd`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_148ab0bd)[^archive]
- **Fecha de archivado:** `2026-12-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.882558, -16.952302, -64.880802, -16.951141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_148ab0bd) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_148ab0bd`).
[^metadata]: Metadatos de abt:predio_148ab0bd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_148ab0bd/datapackage.json`).
