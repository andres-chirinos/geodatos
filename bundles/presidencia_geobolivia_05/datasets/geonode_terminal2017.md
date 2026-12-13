---
type: "Dataset"
title: "Localización de Terminales de Buses Departamentales_ 2017"
description: "Este mapa establece la localización de terminales de buses departamentales en el Estado Plurinacional de Bolivia hasta el año 2017, información de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes (ATT)."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminal2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminal2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/metadata.json"
    title: "Metadatos de geonode:terminal2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Terminales de Buses Departamentales_ 2017"
    alt_label:
      - "geonode:terminal2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_terminal2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminal2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3246
      sha256: "46eaf0afc2cbea9a28523fe36465043f9256ac965750fcff1e3b0a8aca645643"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminal2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3493
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminal2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18068
      sha256: "73451d399cf91102d8c47f99bc454e132099d1d2121cc2c99e8f1149f003c9f4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.793728, -22.08977, -63.16162, -11.064883]
---

# Localización de Terminales de Buses Departamentales_ 2017

Este mapa establece la localización de terminales de buses departamentales en el Estado Plurinacional de Bolivia hasta el año 2017, información de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes (ATT).

## Ficha técnica

- **Capa original:** `geonode:terminal2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_terminal2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminal2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.793728, -22.08977, -63.16162, -11.064883]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminal2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminal2017`).
[^metadata]: Metadatos de geonode:terminal2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminal2017/datapackage.json`).
