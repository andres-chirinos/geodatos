---
type: "Dataset"
title: "predio_1dc47d3b"
description: "Capa vectorial abt:predio_1dc47d3b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1dc47d3b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1dc47d3b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/metadata.json"
    title: "Metadatos de abt:predio_1dc47d3b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_1dc47d3b"
    alt_label:
      - "abt:predio_1dc47d3b"
      - "geodatosbolivia_abt_geo_abt_predio_1dc47d3b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1dc47d3b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1811
      sha256: "0702e2bd4e46028d46154257baa50fd0f42ef4303df06f2ded04c0740e859805"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1dc47d3b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 506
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.540568, -16.593265, -65.536052, -16.589472]
---

# predio_1dc47d3b

Capa vectorial abt:predio_1dc47d3b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_1dc47d3b`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_1dc47d3b`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1dc47d3b)[^archive]
- **Fecha de archivado:** `2026-11-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.540568, -16.593265, -65.536052, -16.589472]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1dc47d3b) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1dc47d3b`).
[^metadata]: Metadatos de abt:predio_1dc47d3b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1dc47d3b/datapackage.json`).
