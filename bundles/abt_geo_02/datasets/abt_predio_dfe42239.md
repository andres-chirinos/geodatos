---
type: "Dataset"
title: "predio_dfe42239"
description: "Capa vectorial abt:predio_dfe42239 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_dfe42239"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_dfe42239)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/metadata.json"
    title: "Metadatos de abt:predio_dfe42239 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_dfe42239"
    alt_label:
      - "abt:predio_dfe42239"
      - "geodatosbolivia_abt_geo_abt_predio_dfe42239"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_dfe42239/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18713
      sha256: "f97abee07cddff32e137022a4b6c5d9ca8d219b59354de6f8ade27a05f89e723"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_dfe42239/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45041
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.421826, -18.924954, -65.416631, -18.914032]
---

# predio_dfe42239

Capa vectorial abt:predio_dfe42239 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_dfe42239`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_dfe42239`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_dfe42239)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.421826, -18.924954, -65.416631, -18.914032]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_dfe42239) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_dfe42239`).
[^metadata]: Metadatos de abt:predio_dfe42239 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_dfe42239/datapackage.json`).
