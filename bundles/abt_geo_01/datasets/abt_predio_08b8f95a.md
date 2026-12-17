---
type: "Dataset"
title: "predio_08b8f95a"
description: "Capa vectorial abt:predio_08b8f95a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_08b8f95a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_08b8f95a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_08b8f95a/metadata.json"
    title: "Metadatos de abt:predio_08b8f95a en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_08b8f95a"
    alt_label:
      - "abt:predio_08b8f95a"
      - "geodatosbolivia_abt_geo_abt_predio_08b8f95a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_08b8f95a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4109
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_08b8f95a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 941
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-65.35537, -19.027, -65.354271, -19.02623]
---

# predio_08b8f95a

Capa vectorial abt:predio_08b8f95a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_08b8f95a`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_08b8f95a`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_08b8f95a)[^archive]
- **Fecha de archivado:** `2026-12-17`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.35537, -19.027, -65.354271, -19.02623]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_08b8f95a) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_08b8f95a`).
[^metadata]: Metadatos de abt:predio_08b8f95a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_08b8f95a/metadata.json`).
