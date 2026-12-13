---
type: "Dataset"
title: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia_ 2013"
description: "El mapa muestra la distribución espacial de los puntos de atención (Agencias, oficinas, ventanillas de atención y cajeros automáticos) de las entidades financieras conocidas como \"Mutuales\" las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia. Elaborado por la Autoridad de Su…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/metadata.json"
    title: "Metadatos de geonode:asfi_mutuales_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia_ 2013"
    alt_label:
      - "geonode:asfi_mutuales_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15244
      sha256: "e7731453e2f0ba9a81c69d53ae321b95c484ee4602205cb6d3526d1896794e45"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54797
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25453
      sha256: "5ef05dcd690bebff0747b05162fbcfd57b4bc960a7a3253ad1351bd9f9f0b753"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.754239, -22.089606, -63.134817, -10.810592]
---

# Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia_ 2013

El mapa muestra la distribución espacial de los puntos de atención (Agencias, oficinas, ventanillas de atención y cajeros automáticos) de las entidades financieras conocidas como "Mutuales" las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_mutuales_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 111
- **Extensión WGS84:** `[-68.754239, -22.089606, -63.134817, -10.810592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_mutuales_2013`).
[^metadata]: Metadatos de geonode:asfi_mutuales_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_mutuales_2013/datapackage.json`).
