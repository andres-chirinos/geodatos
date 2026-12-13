---
type: "Dataset"
title: "predio_a9ae75a6"
description: "Capa vectorial abt:predio_a9ae75a6 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a9ae75a6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_a9ae75a6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/metadata.json"
    title: "Metadatos de abt:predio_a9ae75a6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_a9ae75a6"
    alt_label:
      - "abt:predio_a9ae75a6"
      - "geodatosbolivia_abt_geo_abt_predio_a9ae75a6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_a9ae75a6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81522
      sha256: "8e05bf47091024c8a80729658ac0088909d427b4cf14300ef845dff422af8c66"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_a9ae75a6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 217621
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.23215, -16.815083, -64.666956, -15.807472]
---

# predio_a9ae75a6

Capa vectorial abt:predio_a9ae75a6 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_a9ae75a6`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_a9ae75a6`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a9ae75a6)[^archive]
- **Fecha de archivado:** `2026-11-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.23215, -16.815083, -64.666956, -15.807472]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_a9ae75a6) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a9ae75a6`).
[^metadata]: Metadatos de abt:predio_a9ae75a6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a9ae75a6/datapackage.json`).
