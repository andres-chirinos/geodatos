---
type: "Dataset"
title: "Localización de Proyectos Mi Agua I Bolivia_ 2017"
description: "En el mapa se muestra la ubicación de los proyectos de agua potable y riego del Programa MIAGUA I ejecutados a través del Fondo Nacional de Inversión Productiva y Social (FPS), en sus programas de inversión."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miagua_i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/metadata.json"
    title: "Metadatos de geonode:miagua_i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Proyectos Mi Agua I Bolivia_ 2017"
    alt_label:
      - "geonode:miagua_i"
      - "geodatosbolivia_presidencia_geobolivia_geonode_miagua_i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42816
      sha256: "f9142573322dc980d9891b706f72a52a67d81a5a5295eca492b11ad4fcb192a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 353349
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34200
      sha256: "7c92adcb88a42d44378ab6cf63d527e3cbdeeee9564f5751c3f7e23ee06aae3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567222, -22.733056, -57.7975, -10.059167]
---

# Localización de Proyectos Mi Agua I Bolivia_ 2017

En el mapa se muestra la ubicación de los proyectos de agua potable y riego del Programa MIAGUA I ejecutados a través del Fondo Nacional de Inversión Productiva y Social (FPS), en sus programas de inversión.

## Ficha técnica

- **Capa original:** `geonode:miagua_i`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_miagua_i`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_i)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000
- **Extensión WGS84:** `[-69.567222, -22.733056, -57.7975, -10.059167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miagua_i) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_i`).
[^metadata]: Metadatos de geonode:miagua_i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_i/datapackage.json`).
