---
type: "Dataset"
title: "predio_b1c8cc1e"
description: "Capa vectorial abt:predio_b1c8cc1e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b1c8cc1e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b1c8cc1e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/metadata.json"
    title: "Metadatos de abt:predio_b1c8cc1e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-02T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_b1c8cc1e"
    alt_label:
      - "abt:predio_b1c8cc1e"
      - "geodatosbolivia_abt_geo_abt_predio_b1c8cc1e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b1c8cc1e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13814
      sha256: "5488811cefeec004b07276bb3eb9b5df6e317a86a1d75c58eb614dd6e2a3ced0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b1c8cc1e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27521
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.584094, -19.445029, -64.570022, -19.431039]
---

# predio_b1c8cc1e

Capa vectorial abt:predio_b1c8cc1e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_b1c8cc1e`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_b1c8cc1e`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b1c8cc1e)[^archive]
- **Fecha de archivado:** `2026-12-02`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.584094, -19.445029, -64.570022, -19.431039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b1c8cc1e) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b1c8cc1e`).
[^metadata]: Metadatos de abt:predio_b1c8cc1e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b1c8cc1e/datapackage.json`).
