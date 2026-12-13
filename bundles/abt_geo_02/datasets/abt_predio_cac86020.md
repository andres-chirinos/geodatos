---
type: "Dataset"
title: "predio_cac86020"
description: "Capa vectorial abt:predio_cac86020 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_cac86020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_cac86020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/metadata.json"
    title: "Metadatos de abt:predio_cac86020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_cac86020"
    alt_label:
      - "abt:predio_cac86020"
      - "geodatosbolivia_abt_geo_abt_predio_cac86020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_cac86020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3204
      sha256: "13d50277824f96d09cd1c4aaebb5376e5bc55a25045fa79e71fd7f10f56448c4"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_cac86020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1539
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.460332, -17.483483, -65.458709, -17.481689]
---

# predio_cac86020

Capa vectorial abt:predio_cac86020 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_cac86020`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_cac86020`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_cac86020)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.460332, -17.483483, -65.458709, -17.481689]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_cac86020) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_cac86020`).
[^metadata]: Metadatos de abt:predio_cac86020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cac86020/datapackage.json`).
