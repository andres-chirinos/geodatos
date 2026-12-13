---
type: "Dataset"
title: "Plan operativo anual forestal - POAF Bolivia_ 2012"
description: "Ésta información geográfica muestra los planes operativos anuales forestales (POAF) en Bolivia, instrumentos operativos que se preparan anualmente tomando como base datos del Censo Forestal, en el que se establecen las actividades de aprovechamiento y silviculturales que se ejecutarán en un determi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poaf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poaf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/metadata.json"
    title: "Metadatos de geonode:poaf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan operativo anual forestal - POAF Bolivia_ 2012"
    alt_label:
      - "geonode:poaf"
      - "geodatosbolivia_presidencia_geobolivia_geonode_poaf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poaf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1109306
      sha256: "f39f57b43123fc0e76cb70b0ad0cb22964747d26f67cdc3dfeeb2b88afae5180"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poaf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4375134
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poaf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 470358
      sha256: "b83a759409e23373f49ce0ca0691be93d9b5dc01ec151762348eb2f3d5594e16"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.484138, -22.260371, -57.616982, -9.85463]
---

# Plan operativo anual forestal - POAF Bolivia_ 2012

Ésta información geográfica muestra los planes operativos anuales forestales (POAF) en Bolivia, instrumentos operativos que se preparan anualmente tomando como base datos del Censo Forestal, en el que se establecen las actividades de aprovechamiento y silviculturales que se ejecutarán en un determinado periodo, de acuerdo a lo establecido en el plan general de manejo forestal. Información actualizada y supervisada por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT ) hasta junio de 2012.

## Ficha técnica

- **Capa original:** `geonode:poaf`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_poaf`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poaf)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7989
- **Extensión WGS84:** `[-69.484138, -22.260371, -57.616982, -9.85463]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poaf) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poaf`).
[^metadata]: Metadatos de geonode:poaf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poaf/datapackage.json`).
