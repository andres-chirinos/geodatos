---
type: "Dataset"
title: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia_ 2012"
description: "El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como \"Mutuales\"las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al añ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mutuales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mutuales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/metadata.json"
    title: "Metadatos de geonode:mutuales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia_ 2012"
    alt_label:
      - "geonode:mutuales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mutuales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mutuales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9272
      sha256: "88c7a7419f2118b3984beb742e9f51f629cc65d9f92ede2f9a433392bbf7f824"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mutuales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42665
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mutuales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21245
      sha256: "010fda32cbdb355ff69b7f48ffc534e54144d2948cb59f31e4bfd366a4132937"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.754239, -22.089606, -63.134817, -10.810592]
---

# Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia_ 2012

El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como "Mutuales"las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:mutuales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mutuales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mutuales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114
- **Extensión WGS84:** `[-68.754239, -22.089606, -63.134817, -10.810592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mutuales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mutuales`).
[^metadata]: Metadatos de geonode:mutuales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mutuales/datapackage.json`).
