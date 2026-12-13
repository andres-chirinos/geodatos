---
type: "Dataset"
title: "predio_0cd27fa3"
description: "Capa vectorial abt:predio_0cd27fa3 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0cd27fa3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0cd27fa3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/metadata.json"
    title: "Metadatos de abt:predio_0cd27fa3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_0cd27fa3"
    alt_label:
      - "abt:predio_0cd27fa3"
      - "geodatosbolivia_abt_geo_abt_predio_0cd27fa3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0cd27fa3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7651
      sha256: "9f93bf63808d5e5aa351da374fdab9bb3604e078ccbd6a0330722d22132c901e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0cd27fa3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15904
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.594237, -17.562197, -65.585914, -17.551641]
---

# predio_0cd27fa3

Capa vectorial abt:predio_0cd27fa3 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_0cd27fa3`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_0cd27fa3`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0cd27fa3)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-65.594237, -17.562197, -65.585914, -17.551641]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0cd27fa3) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0cd27fa3`).
[^metadata]: Metadatos de abt:predio_0cd27fa3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0cd27fa3/datapackage.json`).
