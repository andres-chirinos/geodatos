---
type: "Dataset"
title: "predio_9bd7b726"
description: "Capa vectorial abt:predio_9bd7b726 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9bd7b726"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9bd7b726)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/metadata.json"
    title: "Metadatos de abt:predio_9bd7b726 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_9bd7b726"
    alt_label:
      - "abt:predio_9bd7b726"
      - "geodatosbolivia_abt_geo_abt_predio_9bd7b726"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9bd7b726/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7827
      sha256: "159473856aed9c303fea43fac86088d98ff442870b3b7d75c5d0b0ceafc8f8bd"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9bd7b726/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10634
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.61157, -19.265694, -64.605059, -19.255548]
---

# predio_9bd7b726

Capa vectorial abt:predio_9bd7b726 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_9bd7b726`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_9bd7b726`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9bd7b726)[^archive]
- **Fecha de archivado:** `2026-11-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.61157, -19.265694, -64.605059, -19.255548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9bd7b726) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9bd7b726`).
[^metadata]: Metadatos de abt:predio_9bd7b726 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9bd7b726/datapackage.json`).
