---
type: "Dataset"
title: "predio_e2a0dbe4"
description: "Capa vectorial abt:predio_e2a0dbe4 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e2a0dbe4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e2a0dbe4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/metadata.json"
    title: "Metadatos de abt:predio_e2a0dbe4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-01T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_e2a0dbe4"
    alt_label:
      - "abt:predio_e2a0dbe4"
      - "geodatosbolivia_abt_geo_abt_predio_e2a0dbe4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e2a0dbe4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6936
      sha256: "22f8b6e1fb7ddce2be3646124538de425919bc0aab606ba4dafb822296526b6e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e2a0dbe4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8312
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e2a0dbe4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17049
      sha256: "51098805e9fb08e1769a5c8ac104a58ff2501a43434fb8229e2d79b913ac5af3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.548572, -22.23761, -64.545991, -22.233942]
---

# predio_e2a0dbe4

Capa vectorial abt:predio_e2a0dbe4 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_e2a0dbe4`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_e2a0dbe4`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e2a0dbe4)[^archive]
- **Fecha de archivado:** `2026-10-01`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.548572, -22.23761, -64.545991, -22.233942]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e2a0dbe4) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e2a0dbe4`).
[^metadata]: Metadatos de abt:predio_e2a0dbe4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e2a0dbe4/datapackage.json`).
