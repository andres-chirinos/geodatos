---
type: "Dataset"
title: "Localización de Proyectos Mi Agua II Bolivia_ 2017"
description: "En el mapa se muestra la ubicación de los proyectos de agua potable y riego del Programa MIAGUA II ejecutados a través del FPS."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/metadata.json"
    title: "Metadatos de geonode:miagua_ii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Proyectos Mi Agua II Bolivia_ 2017"
    alt_label:
      - "geonode:miagua_ii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43071
      sha256: "6795bdbe6eaef9db4efa4fb2b966f82528db5848d111a3741113874348790032"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 355971
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34274
      sha256: "bed1e735347176504848947f37168cfe3038a57083e73dabd8e1915c1da703fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567479, -22.733056, -57.7975, -10.059167]
---

# Localización de Proyectos Mi Agua II Bolivia_ 2017

En el mapa se muestra la ubicación de los proyectos de agua potable y riego del Programa MIAGUA II ejecutados a través del FPS.

## Ficha técnica

- **Capa original:** `geonode:miagua_ii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1006
- **Extensión WGS84:** `[-69.567479, -22.733056, -57.7975, -10.059167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_ii`).
[^metadata]: Metadatos de geonode:miagua_ii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_ii/datapackage.json`).
