---
type: "Dataset"
title: "predio_29b41af0"
description: "Capa vectorial abt:predio_29b41af0 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_29b41af0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_29b41af0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/metadata.json"
    title: "Metadatos de abt:predio_29b41af0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_29b41af0"
    alt_label:
      - "abt:predio_29b41af0"
      - "geodatosbolivia_abt_geo_abt_predio_29b41af0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_29b41af0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1683
      sha256: "aeba6bea76783408909a178300c4cab42d24814881f5650be66d74ec48ee14fe"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_29b41af0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 492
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.775868, -17.223802, -64.769454, -17.206923]
---

# predio_29b41af0

Capa vectorial abt:predio_29b41af0 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_29b41af0`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_29b41af0`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_29b41af0)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.775868, -17.223802, -64.769454, -17.206923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_29b41af0) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_29b41af0`).
[^metadata]: Metadatos de abt:predio_29b41af0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_29b41af0/datapackage.json`).
