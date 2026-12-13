---
type: "Dataset"
title: "predio_9771b5ec"
description: "Capa vectorial abt:predio_9771b5ec de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9771b5ec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9771b5ec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/metadata.json"
    title: "Metadatos de abt:predio_9771b5ec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_9771b5ec"
    alt_label:
      - "abt:predio_9771b5ec"
      - "geodatosbolivia_abt_geo_abt_predio_9771b5ec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9771b5ec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1683
      sha256: "180a8ddea7a75c06722ab3a76a173b5dd23276b140fc152b30fdadb9810f8eeb"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9771b5ec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 489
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.046889, -18.289087, -60.012515, -18.249001]
---

# predio_9771b5ec

Capa vectorial abt:predio_9771b5ec de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_9771b5ec`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_9771b5ec`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9771b5ec)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-60.046889, -18.289087, -60.012515, -18.249001]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9771b5ec) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9771b5ec`).
[^metadata]: Metadatos de abt:predio_9771b5ec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9771b5ec/datapackage.json`).
