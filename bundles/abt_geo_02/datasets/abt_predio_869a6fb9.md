---
type: "Dataset"
title: "predio_869a6fb9"
description: "Capa vectorial abt:predio_869a6fb9 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_869a6fb9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_869a6fb9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/metadata.json"
    title: "Metadatos de abt:predio_869a6fb9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_869a6fb9"
    alt_label:
      - "abt:predio_869a6fb9"
      - "geodatosbolivia_abt_geo_abt_predio_869a6fb9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_869a6fb9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2577
      sha256: "743fb8c56d85e7b31c13316cf620e295d28b7107ea87fb59a6a8be93d87c2f18"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_869a6fb9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1217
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.868764, -17.126878, -66.859678, -17.118924]
---

# predio_869a6fb9

Capa vectorial abt:predio_869a6fb9 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_869a6fb9`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_869a6fb9`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_869a6fb9)[^archive]
- **Fecha de archivado:** `2026-11-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.868764, -17.126878, -66.859678, -17.118924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_869a6fb9) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_869a6fb9`).
[^metadata]: Metadatos de abt:predio_869a6fb9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_869a6fb9/datapackage.json`).
