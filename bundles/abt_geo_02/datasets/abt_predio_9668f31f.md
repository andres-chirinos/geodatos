---
type: "Dataset"
title: "predio_9668f31f"
description: "Capa vectorial abt:predio_9668f31f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9668f31f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9668f31f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/metadata.json"
    title: "Metadatos de abt:predio_9668f31f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_9668f31f"
    alt_label:
      - "abt:predio_9668f31f"
      - "geodatosbolivia_abt_geo_abt_predio_9668f31f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9668f31f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4881
      sha256: "78c11c33fe298003d88323bb7ac12571bad73fe5b415e1f7605362c87fb672cd"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9668f31f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1967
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.407475, -17.57066, -65.402617, -17.565561]
---

# predio_9668f31f

Capa vectorial abt:predio_9668f31f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_9668f31f`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_9668f31f`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9668f31f)[^archive]
- **Fecha de archivado:** `2026-11-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.407475, -17.57066, -65.402617, -17.565561]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9668f31f) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9668f31f`).
[^metadata]: Metadatos de abt:predio_9668f31f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9668f31f/datapackage.json`).
