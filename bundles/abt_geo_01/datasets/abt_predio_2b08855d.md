---
type: "Dataset"
title: "predio_2b08855d"
description: "Capa vectorial abt:predio_2b08855d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2b08855d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2b08855d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/metadata.json"
    title: "Metadatos de abt:predio_2b08855d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_2b08855d"
    alt_label:
      - "abt:predio_2b08855d"
      - "geodatosbolivia_abt_geo_abt_predio_2b08855d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2b08855d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2278
      sha256: "1bb2350c27f6e48a74fcb138842d3751ca9010bc8ea603374a30079f44c40940"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2b08855d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 574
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.845463, -17.114497, -64.840153, -17.111841]
---

# predio_2b08855d

Capa vectorial abt:predio_2b08855d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_2b08855d`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_2b08855d`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2b08855d)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.845463, -17.114497, -64.840153, -17.111841]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2b08855d) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2b08855d`).
[^metadata]: Metadatos de abt:predio_2b08855d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2b08855d/datapackage.json`).
