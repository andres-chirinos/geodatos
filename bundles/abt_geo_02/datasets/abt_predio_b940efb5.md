---
type: "Dataset"
title: "predio_b940efb5"
description: "Capa vectorial abt:predio_b940efb5 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b940efb5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b940efb5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/metadata.json"
    title: "Metadatos de abt:predio_b940efb5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_b940efb5"
    alt_label:
      - "abt:predio_b940efb5"
      - "geodatosbolivia_abt_geo_abt_predio_b940efb5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b940efb5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5441
      sha256: "8291b52497559d5ebfe3ded6ee82528c6e8e359383ea6d3ccf436b02fa175020"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b940efb5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3808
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.352442, -19.166141, -64.347888, -19.161258]
---

# predio_b940efb5

Capa vectorial abt:predio_b940efb5 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_b940efb5`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_b940efb5`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b940efb5)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.352442, -19.166141, -64.347888, -19.161258]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b940efb5) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b940efb5`).
[^metadata]: Metadatos de abt:predio_b940efb5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b940efb5/datapackage.json`).
