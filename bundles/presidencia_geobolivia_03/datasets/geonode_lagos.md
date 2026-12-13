---
type: "Dataset"
title: "Lagos del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa presenta la distribución de los lagos en el territorio nacional, es una masa permanente de agua que se halla depositada en las depresiones de un terreno. Elaborado por el Instituto Geográfico Militar Servicio Nacional de Hidrografia Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lagos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lagos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/metadata.json"
    title: "Metadatos de geonode:lagos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lagos del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:lagos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lagos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lagos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18278365
      sha256: "87c7f98aa37eb31aa1527556d7d594ba1c954d3b78fa295a0bd153f3eccf25a2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lagos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65934333
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lagos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2112538
      sha256: "53e7c6557fe7957d02412941df308a0ce5ca572347252a6223c5e9951e885f92"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.971254, -22.874583, -57.440197, -9.752957]
---

# Lagos del Estado Plurinacional de Bolivia_ 2016

Este mapa presenta la distribución de los lagos en el territorio nacional, es una masa permanente de agua que se halla depositada en las depresiones de un terreno. Elaborado por el Instituto Geográfico Militar Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `geonode:lagos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lagos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lagos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8507
- **Extensión WGS84:** `[-69.971254, -22.874583, -57.440197, -9.752957]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lagos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lagos`).
[^metadata]: Metadatos de geonode:lagos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos/datapackage.json`).
