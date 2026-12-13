---
type: "Dataset"
title: "predio_2dbaf0e4"
description: "Capa vectorial abt:predio_2dbaf0e4 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2dbaf0e4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2dbaf0e4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/metadata.json"
    title: "Metadatos de abt:predio_2dbaf0e4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_2dbaf0e4"
    alt_label:
      - "abt:predio_2dbaf0e4"
      - "geodatosbolivia_abt_geo_abt_predio_2dbaf0e4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2dbaf0e4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4926
      sha256: "3ec885ca84a38f1cdaf9651eabe4bb39313d3c23988ff20b96e3d2aa585c0712"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2dbaf0e4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2275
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.975412, -17.102515, -65.970476, -17.098272]
---

# predio_2dbaf0e4

Capa vectorial abt:predio_2dbaf0e4 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_2dbaf0e4`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_2dbaf0e4`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2dbaf0e4)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.975412, -17.102515, -65.970476, -17.098272]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2dbaf0e4) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2dbaf0e4`).
[^metadata]: Metadatos de abt:predio_2dbaf0e4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2dbaf0e4/datapackage.json`).
