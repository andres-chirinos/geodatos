---
type: "Dataset"
title: "predio_cfc3b927"
description: "Capa vectorial abt:predio_cfc3b927 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_cfc3b927"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_cfc3b927)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/metadata.json"
    title: "Metadatos de abt:predio_cfc3b927 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_cfc3b927"
    alt_label:
      - "abt:predio_cfc3b927"
      - "geodatosbolivia_abt_geo_abt_predio_cfc3b927"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_cfc3b927/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15277
      sha256: "532c211f1fb82c4df77b8211ca7dd3cece1f88f39d18f1fbef4c9c7b8a141149"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_cfc3b927/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26173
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.554779, -17.484476, -65.552239, -17.479631]
---

# predio_cfc3b927

Capa vectorial abt:predio_cfc3b927 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_cfc3b927`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_cfc3b927`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_cfc3b927)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.554779, -17.484476, -65.552239, -17.479631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_cfc3b927) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_cfc3b927`).
[^metadata]: Metadatos de abt:predio_cfc3b927 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_cfc3b927/datapackage.json`).
