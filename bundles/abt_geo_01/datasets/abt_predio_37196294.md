---
type: "Dataset"
title: "predio_37196294"
description: "Capa vectorial abt:predio_37196294 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_37196294"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_37196294)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/metadata.json"
    title: "Metadatos de abt:predio_37196294 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_37196294"
    alt_label:
      - "abt:predio_37196294"
      - "geodatosbolivia_abt_geo_abt_predio_37196294"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_37196294/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5433
      sha256: "b80e663c373cc6c762ae932a59415933e2bbb0a852c4e33e661fe14fe2d36796"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_37196294/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3414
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.641219, -17.858093, -65.637764, -17.850121]
---

# predio_37196294

Capa vectorial abt:predio_37196294 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_37196294`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_37196294`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_37196294)[^archive]
- **Fecha de archivado:** `2026-11-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.641219, -17.858093, -65.637764, -17.850121]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_37196294) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_37196294`).
[^metadata]: Metadatos de abt:predio_37196294 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_37196294/datapackage.json`).
