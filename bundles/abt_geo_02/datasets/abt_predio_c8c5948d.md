---
type: "Dataset"
title: "predio_c8c5948d"
description: "Capa vectorial abt:predio_c8c5948d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c8c5948d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_c8c5948d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/metadata.json"
    title: "Metadatos de abt:predio_c8c5948d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_c8c5948d"
    alt_label:
      - "abt:predio_c8c5948d"
      - "geodatosbolivia_abt_geo_abt_predio_c8c5948d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_c8c5948d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7517
      sha256: "19c55444c956423472fac20b63f2b282b6eb543bc68c731399e6339256a93af2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_c8c5948d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10050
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.363881, -18.961182, -65.359114, -18.95801]
---

# predio_c8c5948d

Capa vectorial abt:predio_c8c5948d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_c8c5948d`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_c8c5948d`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c8c5948d)[^archive]
- **Fecha de archivado:** `2026-12-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.363881, -18.961182, -65.359114, -18.95801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_c8c5948d) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c8c5948d`).
[^metadata]: Metadatos de abt:predio_c8c5948d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c8c5948d/datapackage.json`).
