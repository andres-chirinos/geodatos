---
type: "Dataset"
title: "Mapa de grandes regiones de Bolivia"
description: "El mapa muestra las cinco grandes regiones que cubren el territorio nacional, definidas en función de sus características físicas, biológicas y climáticas. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) en el año 2012 a escala 1:5500000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/metadata.json"
    title: "Metadatos de geonode:grandes_regiones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de grandes regiones de Bolivia"
    alt_label:
      - "geonode:grandes_regiones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 507487
      sha256: "406857c07a66602edfbec6c7db11a0ec6c4c75cac7160c197632b2d14e113e0d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 962108
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97170
      sha256: "aa00f68e03eb5d747174b51ad9526f097a30efd3a0549dbe02d713237aaeaa6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644495, -22.905969, -57.454167, -9.669053]
---

# Mapa de grandes regiones de Bolivia

El mapa muestra las cinco grandes regiones que cubren el territorio nacional, definidas en función de sus características físicas, biológicas y climáticas. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) en el año 2012 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:grandes_regiones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.644495, -22.905969, -57.454167, -9.669053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grandes_regiones`).
[^metadata]: Metadatos de geonode:grandes_regiones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grandes_regiones/datapackage.json`).
