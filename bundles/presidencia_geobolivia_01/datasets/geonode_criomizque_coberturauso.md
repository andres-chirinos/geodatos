---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Cobertura y Uso de Suelos_ Bolivia"
description: "El mapa muestra la zonificación de Coberturas y Uso de Suelos en el marco del Plan Director de la Cuenca del Río Mizque, las tipologías son: Cultivos, extracción de minerales, extracción de agua, productos no maderables, etc. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/metadata.json"
    title: "Metadatos de geonode:criomizque_coberturauso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Cobertura y Uso de Suelos_ Bolivia"
    alt_label:
      - "geonode:criomizque_coberturauso"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3079193
      sha256: "40c6f30d8ffc80e1a7005bd18b0adeb687ca4cec3a30e125585203ea5f1c0253"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6391024
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1637804
      sha256: "259afc8dd9aee5a035c0afafbdf333ea146dbaf482c1eeaf1a2c9e474de1269f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Cobertura y Uso de Suelos_ Bolivia

El mapa muestra la zonificación de Coberturas y Uso de Suelos en el marco del Plan Director de la Cuenca del Río Mizque, las tipologías son: Cultivos, extracción de minerales, extracción de agua, productos no maderables, etc. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_coberturauso`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_coberturauso`).
[^metadata]: Metadatos de geonode:criomizque_coberturauso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_coberturauso/datapackage.json`).
