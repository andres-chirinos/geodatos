---
type: "Dataset"
title: "predio_24b0da2a"
description: "Capa vectorial abt:predio_24b0da2a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_24b0da2a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_24b0da2a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/metadata.json"
    title: "Metadatos de abt:predio_24b0da2a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_24b0da2a"
    alt_label:
      - "abt:predio_24b0da2a"
      - "geodatosbolivia_abt_geo_abt_predio_24b0da2a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_24b0da2a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4704
      sha256: "6654a25802a75e4e21ff9711edc5393d6dbbfcf4cf857d0f239104333781e580"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_24b0da2a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7732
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.472539, -17.472822, -65.468159, -17.466818]
---

# predio_24b0da2a

Capa vectorial abt:predio_24b0da2a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_24b0da2a`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_24b0da2a`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_24b0da2a)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.472539, -17.472822, -65.468159, -17.466818]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_24b0da2a) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_24b0da2a`).
[^metadata]: Metadatos de abt:predio_24b0da2a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_24b0da2a/datapackage.json`).
