---
type: "Dataset"
title: "predio_ff0594c1"
description: "Capa vectorial abt:predio_ff0594c1 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ff0594c1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ff0594c1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/metadata.json"
    title: "Metadatos de abt:predio_ff0594c1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_ff0594c1"
    alt_label:
      - "abt:predio_ff0594c1"
      - "geodatosbolivia_abt_geo_abt_predio_ff0594c1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ff0594c1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5119
      sha256: "e130d0b46aea30eea4abbf768f3e488c7ca67d2b6a7da793616eececeea72426"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ff0594c1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2797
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.45567, -17.756863, -65.453256, -17.7529]
---

# predio_ff0594c1

Capa vectorial abt:predio_ff0594c1 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_ff0594c1`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_ff0594c1`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ff0594c1)[^archive]
- **Fecha de archivado:** `2026-12-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.45567, -17.756863, -65.453256, -17.7529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ff0594c1) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ff0594c1`).
[^metadata]: Metadatos de abt:predio_ff0594c1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ff0594c1/datapackage.json`).
