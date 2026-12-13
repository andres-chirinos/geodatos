---
type: "Dataset"
title: "predio_199ac025"
description: "Capa vectorial abt:predio_199ac025 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_199ac025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_199ac025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/metadata.json"
    title: "Metadatos de abt:predio_199ac025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_199ac025"
    alt_label:
      - "abt:predio_199ac025"
      - "geodatosbolivia_abt_geo_abt_predio_199ac025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_199ac025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7974
      sha256: "30ceb48621a6503166fc4350e8e7541fdaa6f3d7edd388f822ebc6d3d0358d37"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_199ac025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11134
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.710411, -19.171645, -64.700282, -19.162318]
---

# predio_199ac025

Capa vectorial abt:predio_199ac025 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_199ac025`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_199ac025`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_199ac025)[^archive]
- **Fecha de archivado:** `2026-11-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.710411, -19.171645, -64.700282, -19.162318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_199ac025) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_199ac025`).
[^metadata]: Metadatos de abt:predio_199ac025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_199ac025/datapackage.json`).
