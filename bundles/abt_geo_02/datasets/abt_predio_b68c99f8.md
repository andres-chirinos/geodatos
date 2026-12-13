---
type: "Dataset"
title: "predio_b68c99f8"
description: "Capa vectorial abt:predio_b68c99f8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b68c99f8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b68c99f8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/metadata.json"
    title: "Metadatos de abt:predio_b68c99f8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_b68c99f8"
    alt_label:
      - "abt:predio_b68c99f8"
      - "geodatosbolivia_abt_geo_abt_predio_b68c99f8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b68c99f8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4383
      sha256: "403cde00f6a71738566e6b658aabd7aea1b67de86b0627838b3e19664ff011cc"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b68c99f8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1076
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.610086, -17.855557, -65.607658, -17.853066]
---

# predio_b68c99f8

Capa vectorial abt:predio_b68c99f8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_b68c99f8`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_b68c99f8`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b68c99f8)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.610086, -17.855557, -65.607658, -17.853066]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b68c99f8) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b68c99f8`).
[^metadata]: Metadatos de abt:predio_b68c99f8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b68c99f8/datapackage.json`).
