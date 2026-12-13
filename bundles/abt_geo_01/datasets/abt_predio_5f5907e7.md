---
type: "Dataset"
title: "predio_5f5907e7"
description: "Capa vectorial abt:predio_5f5907e7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_5f5907e7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_5f5907e7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/metadata.json"
    title: "Metadatos de abt:predio_5f5907e7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_5f5907e7"
    alt_label:
      - "abt:predio_5f5907e7"
      - "geodatosbolivia_abt_geo_abt_predio_5f5907e7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_5f5907e7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5784
      sha256: "c603b81272fe8bca175d7050acc1d8aca80e8e0c54a4d354104c57d05b103f07"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_5f5907e7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4074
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.373327, -18.950389, -65.368, -18.946331]
---

# predio_5f5907e7

Capa vectorial abt:predio_5f5907e7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_5f5907e7`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_5f5907e7`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_5f5907e7)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.373327, -18.950389, -65.368, -18.946331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_5f5907e7) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_5f5907e7`).
[^metadata]: Metadatos de abt:predio_5f5907e7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_5f5907e7/datapackage.json`).
