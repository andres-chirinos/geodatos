---
type: "Dataset"
title: "predio_18f8b7aa"
description: "Capa vectorial abt:predio_18f8b7aa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_18f8b7aa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_18f8b7aa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/metadata.json"
    title: "Metadatos de abt:predio_18f8b7aa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_18f8b7aa"
    alt_label:
      - "abt:predio_18f8b7aa"
      - "geodatosbolivia_abt_geo_abt_predio_18f8b7aa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_18f8b7aa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4148
      sha256: "4b6320642f33daa9ddccb8571b1c7c56b9b3b19ac70fcca1606d5a45519c5a1c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_18f8b7aa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1527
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.447145, -17.131135, -64.416424, -17.099999]
---

# predio_18f8b7aa

Capa vectorial abt:predio_18f8b7aa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_18f8b7aa`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_18f8b7aa`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_18f8b7aa)[^archive]
- **Fecha de archivado:** `2026-11-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.447145, -17.131135, -64.416424, -17.099999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_18f8b7aa) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_18f8b7aa`).
[^metadata]: Metadatos de abt:predio_18f8b7aa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_18f8b7aa/datapackage.json`).
