---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Fisiografia_ Bolivia"
description: "Muestra la georreferenciación e información de unidades fisiográficas del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_fisiografia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Fisiografia_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_fisiografia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 263168
      sha256: "cf750a689d3432bcfa7f468b41891d46039fcfeed06a7659f297a1ee05f2aea3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 640449
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 141889
      sha256: "90d6c21c0de0021e092f9ad95d35827a475001279db427af9b06cbde50946391"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director de la Cuenca Río Guadalquivir - Fisiografia_ Bolivia

Muestra la georreferenciación e información de unidades fisiográficas del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_fisiografia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_fisiografia`).
[^metadata]: Metadatos de geonode:cguadalquivir_fisiografia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_fisiografia/datapackage.json`).
