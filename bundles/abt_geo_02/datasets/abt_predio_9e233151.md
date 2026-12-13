---
type: "Dataset"
title: "predio_9e233151"
description: "Capa vectorial abt:predio_9e233151 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9e233151"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9e233151)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/metadata.json"
    title: "Metadatos de abt:predio_9e233151 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_9e233151"
    alt_label:
      - "abt:predio_9e233151"
      - "geodatosbolivia_abt_geo_abt_predio_9e233151"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9e233151/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13089
      sha256: "fd837e998010a957a6d901d4083bfd0e4efd684b8245c975a4460b40f1272a74"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9e233151/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18441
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.713051, -17.705485, -65.693936, -17.683655]
---

# predio_9e233151

Capa vectorial abt:predio_9e233151 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_9e233151`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_9e233151`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9e233151)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.713051, -17.705485, -65.693936, -17.683655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9e233151) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9e233151`).
[^metadata]: Metadatos de abt:predio_9e233151 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e233151/datapackage.json`).
