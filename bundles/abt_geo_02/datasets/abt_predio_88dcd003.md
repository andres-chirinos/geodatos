---
type: "Dataset"
title: "predio_88dcd003"
description: "Capa vectorial abt:predio_88dcd003 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_88dcd003"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_88dcd003)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/metadata.json"
    title: "Metadatos de abt:predio_88dcd003 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_88dcd003"
    alt_label:
      - "abt:predio_88dcd003"
      - "geodatosbolivia_abt_geo_abt_predio_88dcd003"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_88dcd003/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 282974
      sha256: "1e6b7cf9e4baa9912fea7118f2f52e14a0085ae9aeb504a0cf8b981afdf7af27"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_88dcd003/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 649892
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.575514, -17.587265, -66.5504, -17.563171]
---

# predio_88dcd003

Capa vectorial abt:predio_88dcd003 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_88dcd003`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_88dcd003`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_88dcd003)[^archive]
- **Fecha de archivado:** `2026-12-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.575514, -17.587265, -66.5504, -17.563171]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_88dcd003) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_88dcd003`).
[^metadata]: Metadatos de abt:predio_88dcd003 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_88dcd003/datapackage.json`).
