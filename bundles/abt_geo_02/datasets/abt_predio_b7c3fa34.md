---
type: "Dataset"
title: "predio_b7c3fa34"
description: "Capa vectorial abt:predio_b7c3fa34 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b7c3fa34"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b7c3fa34)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/metadata.json"
    title: "Metadatos de abt:predio_b7c3fa34 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_b7c3fa34"
    alt_label:
      - "abt:predio_b7c3fa34"
      - "geodatosbolivia_abt_geo_abt_predio_b7c3fa34"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b7c3fa34/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9936
      sha256: "99e7dd3e22c41269814219d4d554eeeafea1e90c99221613d027a0dd434f843c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b7c3fa34/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8878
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.467773, -17.485973, -65.450696, -17.462493]
---

# predio_b7c3fa34

Capa vectorial abt:predio_b7c3fa34 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_b7c3fa34`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_b7c3fa34`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b7c3fa34)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.467773, -17.485973, -65.450696, -17.462493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b7c3fa34) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b7c3fa34`).
[^metadata]: Metadatos de abt:predio_b7c3fa34 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b7c3fa34/datapackage.json`).
