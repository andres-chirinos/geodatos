---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Sistemas de Riego_ Bolivia"
description: "El mapa muestra la distribución de Sistemas de Riego publicación realizada en Diciembre 2012. Dato del Viceministerio de Recursos Hídricos y Riego a julio 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_sistema_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Sistemas de Riego_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_sistema_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32439
      sha256: "8567bc463f00da289963fe29be999c79abbcab356b700be0f1350faa51c6f06c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 192926
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58602
      sha256: "eb0fd35f1d858597bb1ccd4a24f885c8c46f9d1d17c142e4a3e23f71ca1ccc63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.99526, -22.046237, -64.438889, -21.260278]
---

# Plan Director de la Cuenca Río Guadalquivir - Sistemas de Riego_ Bolivia

El mapa muestra la distribución de Sistemas de Riego publicación realizada en Diciembre 2012. Dato del Viceministerio de Recursos Hídricos y Riego a julio 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_sistema_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 324
- **Extensión WGS84:** `[-64.99526, -22.046237, -64.438889, -21.260278]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_sistema_riego`).
[^metadata]: Metadatos de geonode:cguadalquivir_sistema_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_sistema_riego/datapackage.json`).
