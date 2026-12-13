---
type: "Dataset"
title: "Plan de Uso del Suelo por Subcategorías de Uso Departamento del Beni_ Bolivia 2019"
description: "El mapa muestra las 10 Subcategorías del Plan de Uso del Suelo (PLUS) del Departamento Beni que son: Agropecuario Intensivo y Extensivo, Agropecuario Extensivo Bajo Manejo, Agropecuario Extensivo Estacional, Agrosilvopastorial, Forestal Maderable, Forestal Múltiple, Áreas Naturales Protegidas, Área…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/metadata.json"
    title: "Metadatos de geonode:plus_beni_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Uso del Suelo por Subcategorías de Uso Departamento del Beni_ Bolivia 2019"
    alt_label:
      - "geonode:plus_beni_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4027095
      sha256: "4bcba7b739015045e63550d67e39aba216690930f8d3e240d25834746e1db89f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8085207
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1017805
      sha256: "ee9007fc5df237ea379fbed4b41a5a941149e6e28b086662c18f8a61d1d27094"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.563893, -17.166834, -61.515785, -10.380618]
---

# Plan de Uso del Suelo por Subcategorías de Uso Departamento del Beni_ Bolivia 2019

El mapa muestra las 10 Subcategorías del Plan de Uso del Suelo (PLUS) del Departamento Beni que son: Agropecuario Intensivo y Extensivo, Agropecuario Extensivo Bajo Manejo, Agropecuario Extensivo Estacional, Agrosilvopastorial, Forestal Maderable, Forestal Múltiple, Áreas Naturales Protegidas, Áreas de Protección y uso Agrosilvopastorial, Cuerpos de agua. El Plan de Uso de Suelo es un instrumento técnico normativo del ordenamiento territorial que delimita espacios geográficos y asigna uso al suelo, tiene como objetivo el manejo y uso sostenible de los recursos naturales. Información obtenida del Viceministerio de Tierras a noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:plus_beni_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-67.563893, -17.166834, -61.515785, -10.380618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plus_beni_2019`).
[^metadata]: Metadatos de geonode:plus_beni_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_beni_2019/datapackage.json`).
