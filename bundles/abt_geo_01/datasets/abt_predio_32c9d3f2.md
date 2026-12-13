---
type: "Dataset"
title: "predio_32c9d3f2"
description: "Capa vectorial abt:predio_32c9d3f2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_32c9d3f2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_32c9d3f2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/metadata.json"
    title: "Metadatos de abt:predio_32c9d3f2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_32c9d3f2"
    alt_label:
      - "abt:predio_32c9d3f2"
      - "geodatosbolivia_abt_geo_abt_predio_32c9d3f2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_32c9d3f2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80168
      sha256: "4418e5e635086c7d41a5dcb8b373ef71244aa21a7a4004ec1aec0d60fdb4e8bd"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_32c9d3f2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 229516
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.014113, -17.409093, -66.988617, -17.382218]
---

# predio_32c9d3f2

Capa vectorial abt:predio_32c9d3f2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_32c9d3f2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_32c9d3f2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_32c9d3f2)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.014113, -17.409093, -66.988617, -17.382218]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_32c9d3f2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_32c9d3f2`).
[^metadata]: Metadatos de abt:predio_32c9d3f2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_32c9d3f2/datapackage.json`).
