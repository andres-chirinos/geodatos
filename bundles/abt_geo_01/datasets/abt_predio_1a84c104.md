---
type: "Dataset"
title: "predio_1a84c104"
description: "Capa vectorial abt:predio_1a84c104 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1a84c104"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1a84c104)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/metadata.json"
    title: "Metadatos de abt:predio_1a84c104 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-09T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_1a84c104"
    alt_label:
      - "abt:predio_1a84c104"
      - "geodatosbolivia_abt_geo_abt_predio_1a84c104"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1a84c104/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3953
      sha256: "980aab3d5e2c4784d449fc49a681cc0593be3832f005789eeb8fc2acafc4fc0b"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_1a84c104/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 942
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.661646, -17.147586, -64.653779, -17.131097]
---

# predio_1a84c104

Capa vectorial abt:predio_1a84c104 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_1a84c104`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_1a84c104`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1a84c104)[^archive]
- **Fecha de archivado:** `2026-12-09`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.661646, -17.147586, -64.653779, -17.131097]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_1a84c104) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_1a84c104`).
[^metadata]: Metadatos de abt:predio_1a84c104 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_1a84c104/datapackage.json`).
