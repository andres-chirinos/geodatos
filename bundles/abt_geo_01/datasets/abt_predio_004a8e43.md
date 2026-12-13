---
type: "Dataset"
title: "predio_004a8e43"
description: "Capa vectorial abt:predio_004a8e43 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_004a8e43"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_004a8e43)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/metadata.json"
    title: "Metadatos de abt:predio_004a8e43 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-02T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_004a8e43"
    alt_label:
      - "abt:predio_004a8e43"
      - "geodatosbolivia_abt_geo_abt_predio_004a8e43"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_004a8e43/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13814
      sha256: "f4bbaa19619d3bcd3067293cc817137636dd91fa2d464aea38e37010cb5125d5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_004a8e43/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27521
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.584094, -19.445029, -64.570022, -19.431039]
---

# predio_004a8e43

Capa vectorial abt:predio_004a8e43 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_004a8e43`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_004a8e43`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_004a8e43)[^archive]
- **Fecha de archivado:** `2026-12-02`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.584094, -19.445029, -64.570022, -19.431039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_004a8e43) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_004a8e43`).
[^metadata]: Metadatos de abt:predio_004a8e43 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_004a8e43/datapackage.json`).
