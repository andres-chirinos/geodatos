---
type: "Dataset"
title: "Mapa de porcentaje de población quechua hablante_ Bolivia 2012"
description: "Este mapa presenta la distribución espacial de la población quechua hablante en Bolivia que comprende los valles interandinos situados en los departamentos de Cochabamba, Chuquisaca y Potosí, también existen poblaciones quechuas en los departamentos de Tarija y Oruro y en un enclave al norte del de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/metadata.json"
    title: "Metadatos de geonode:areasaccesocomunidades_quechuahablante en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de porcentaje de población quechua hablante_ Bolivia 2012"
    alt_label:
      - "geonode:areasaccesocomunidades_quechuahablante"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10420300
      sha256: "c31ae216040f02f830018ed236155f36ee917f5551450f2352775a0f47ef35da"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47622205
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5112661
      sha256: "e7d4a04e55cfeb4ff2c0f4d7ef118dbf83b8d23cfb31f249fcc1d311e128b582"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642887, -22.903357, -57.454568, -9.66996]
---

# Mapa de porcentaje de población quechua hablante_ Bolivia 2012

Este mapa presenta la distribución espacial de la población quechua hablante en Bolivia que comprende los valles interandinos situados en los departamentos de Cochabamba, Chuquisaca y Potosí, también existen poblaciones quechuas en los departamentos de Tarija y Oruro y en un enclave al norte del departamento de La Paz. Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesiblidad segun Boillat, 2012.

## Ficha técnica

- **Capa original:** `geonode:areasaccesocomunidades_quechuahablante`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13856
- **Extensión WGS84:** `[-69.642887, -22.903357, -57.454568, -9.66996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_quechuahablante`).
[^metadata]: Metadatos de geonode:areasaccesocomunidades_quechuahablante en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_quechuahablante/datapackage.json`).
