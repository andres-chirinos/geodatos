---
type: "Dataset"
title: "predio_f8343d94"
description: "Capa vectorial abt:predio_f8343d94 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f8343d94"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f8343d94)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/metadata.json"
    title: "Metadatos de abt:predio_f8343d94 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f8343d94"
    alt_label:
      - "abt:predio_f8343d94"
      - "geodatosbolivia_abt_geo_abt_predio_f8343d94"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f8343d94/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11678
      sha256: "702435599a2fc65474eec1cb3f56f3d00738460f87c902b5499140012be9e290"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f8343d94/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13481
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.561999, -17.482412, -65.554327, -17.47589]
---

# predio_f8343d94

Capa vectorial abt:predio_f8343d94 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f8343d94`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f8343d94`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f8343d94)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.561999, -17.482412, -65.554327, -17.47589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f8343d94) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f8343d94`).
[^metadata]: Metadatos de abt:predio_f8343d94 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f8343d94/datapackage.json`).
