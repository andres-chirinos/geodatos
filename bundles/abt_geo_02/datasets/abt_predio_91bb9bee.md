---
type: "Dataset"
title: "predio_91bb9bee"
description: "Capa vectorial abt:predio_91bb9bee de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_91bb9bee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_91bb9bee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/metadata.json"
    title: "Metadatos de abt:predio_91bb9bee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_91bb9bee"
    alt_label:
      - "abt:predio_91bb9bee"
      - "geodatosbolivia_abt_geo_abt_predio_91bb9bee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_91bb9bee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4237
      sha256: "bb2b965fc1b61711c286640c4bbc612e0b934be15c63c39aac6e45e67100c0af"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_91bb9bee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1584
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.446706, -17.131496, -64.415955, -17.100332]
---

# predio_91bb9bee

Capa vectorial abt:predio_91bb9bee de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_91bb9bee`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_91bb9bee`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_91bb9bee)[^archive]
- **Fecha de archivado:** `2026-11-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.446706, -17.131496, -64.415955, -17.100332]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_91bb9bee) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_91bb9bee`).
[^metadata]: Metadatos de abt:predio_91bb9bee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_91bb9bee/datapackage.json`).
