---
type: "Dataset"
title: "predio_3b45d7ae"
description: "Capa vectorial abt:predio_3b45d7ae de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3b45d7ae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3b45d7ae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/metadata.json"
    title: "Metadatos de abt:predio_3b45d7ae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_3b45d7ae"
    alt_label:
      - "abt:predio_3b45d7ae"
      - "geodatosbolivia_abt_geo_abt_predio_3b45d7ae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3b45d7ae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2475
      sha256: "d7144513e267e167a8389a4ea8f1537095f51f0b7be6be8469d1c06a5372479f"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3b45d7ae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2787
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.373304, -18.945078, -65.37149, -18.94361]
---

# predio_3b45d7ae

Capa vectorial abt:predio_3b45d7ae de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_3b45d7ae`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_3b45d7ae`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3b45d7ae)[^archive]
- **Fecha de archivado:** `2026-12-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.373304, -18.945078, -65.37149, -18.94361]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3b45d7ae) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3b45d7ae`).
[^metadata]: Metadatos de abt:predio_3b45d7ae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3b45d7ae/datapackage.json`).
