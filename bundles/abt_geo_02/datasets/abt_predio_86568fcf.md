---
type: "Dataset"
title: "predio_86568fcf"
description: "Capa vectorial abt:predio_86568fcf de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_86568fcf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_86568fcf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/metadata.json"
    title: "Metadatos de abt:predio_86568fcf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_86568fcf"
    alt_label:
      - "abt:predio_86568fcf"
      - "geodatosbolivia_abt_geo_abt_predio_86568fcf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_86568fcf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3243
      sha256: "db86eef7ecde514f9612b25219a509af61f87d5c31ab6373937431b5f8983050"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_86568fcf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 715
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.61007, -17.855538, -65.608868, -17.854391]
---

# predio_86568fcf

Capa vectorial abt:predio_86568fcf de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_86568fcf`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_86568fcf`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_86568fcf)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.61007, -17.855538, -65.608868, -17.854391]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_86568fcf) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_86568fcf`).
[^metadata]: Metadatos de abt:predio_86568fcf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_86568fcf/datapackage.json`).
