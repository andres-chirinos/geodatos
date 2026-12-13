---
type: "Dataset"
title: "predio_2e7e969b"
description: "Capa vectorial abt:predio_2e7e969b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2e7e969b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2e7e969b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/metadata.json"
    title: "Metadatos de abt:predio_2e7e969b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_2e7e969b"
    alt_label:
      - "abt:predio_2e7e969b"
      - "geodatosbolivia_abt_geo_abt_predio_2e7e969b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2e7e969b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2869
      sha256: "b91b113c58627164a29027ba308172ddfd25627b4f401520878484c1f9e74691"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2e7e969b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2286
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.609747, -17.810756, -65.607138, -17.806494]
---

# predio_2e7e969b

Capa vectorial abt:predio_2e7e969b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_2e7e969b`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_2e7e969b`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2e7e969b)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.609747, -17.810756, -65.607138, -17.806494]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2e7e969b) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2e7e969b`).
[^metadata]: Metadatos de abt:predio_2e7e969b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2e7e969b/datapackage.json`).
