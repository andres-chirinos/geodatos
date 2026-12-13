---
type: "Dataset"
title: "predio_f479ff6b"
description: "Capa vectorial abt:predio_f479ff6b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f479ff6b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f479ff6b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/metadata.json"
    title: "Metadatos de abt:predio_f479ff6b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f479ff6b"
    alt_label:
      - "abt:predio_f479ff6b"
      - "geodatosbolivia_abt_geo_abt_predio_f479ff6b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f479ff6b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4661
      sha256: "46741759e89dd71679dfe45913a2796e4199a6de7fdb849ecd8088a6f07bdd40"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f479ff6b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1441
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.416, -17.599479, -65.415298, -17.596917]
---

# predio_f479ff6b

Capa vectorial abt:predio_f479ff6b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f479ff6b`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f479ff6b`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f479ff6b)[^archive]
- **Fecha de archivado:** `2026-11-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.416, -17.599479, -65.415298, -17.596917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f479ff6b) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f479ff6b`).
[^metadata]: Metadatos de abt:predio_f479ff6b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f479ff6b/datapackage.json`).
