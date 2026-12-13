---
type: "Dataset"
title: "predio_8d93649e"
description: "Capa vectorial abt:predio_8d93649e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_8d93649e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_8d93649e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/metadata.json"
    title: "Metadatos de abt:predio_8d93649e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_8d93649e"
    alt_label:
      - "abt:predio_8d93649e"
      - "geodatosbolivia_abt_geo_abt_predio_8d93649e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_8d93649e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3661
      sha256: "d87042f593096f370588596ff85413d6cb7c3149a103ba81e4a8af410798ac37"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_8d93649e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1865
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.701307, -19.179715, -64.699238, -19.177684]
---

# predio_8d93649e

Capa vectorial abt:predio_8d93649e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_8d93649e`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_8d93649e`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_8d93649e)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.701307, -19.179715, -64.699238, -19.177684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_8d93649e) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_8d93649e`).
[^metadata]: Metadatos de abt:predio_8d93649e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_8d93649e/datapackage.json`).
