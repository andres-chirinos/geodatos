---
type: "Dataset"
title: "predio_e1216baa"
description: "Capa vectorial abt:predio_e1216baa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e1216baa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e1216baa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/metadata.json"
    title: "Metadatos de abt:predio_e1216baa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_e1216baa"
    alt_label:
      - "abt:predio_e1216baa"
      - "geodatosbolivia_abt_geo_abt_predio_e1216baa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e1216baa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2475
      sha256: "a4d870fc5b7bc4bfc40262630ea586cc97fd797a48bdd000ab01182773c32bee"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e1216baa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2686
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.373304, -18.945078, -65.37149, -18.94361]
---

# predio_e1216baa

Capa vectorial abt:predio_e1216baa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_e1216baa`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_e1216baa`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e1216baa)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.373304, -18.945078, -65.37149, -18.94361]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e1216baa) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e1216baa`).
[^metadata]: Metadatos de abt:predio_e1216baa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e1216baa/datapackage.json`).
