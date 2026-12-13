---
type: "Dataset"
title: "Proyectos Modelo para el Área Rural del Municipio de La Paz"
description: "La estructuración y ocupación constituyen componentes fundamentales del Ordenamiento y Desarrollo para el área rural del Municipio de La Paz, este nuevo enfoque propone la proyección de vías que integren a todo el Municipio, conectando los centros poblados primarios de los distritos Zongo y Hampatu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/metadata.json"
    title: "Metadatos de geonode:vias_proyectadas_ruralwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Modelo para el Área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:vias_proyectadas_ruralwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11899
      sha256: "8174e363e12f1579e4485f2f971e34dfa42e9aa2a0fe5554d8d966d5de0410d4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20678
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27922
      sha256: "63dc8fe2a889e9623778ffc91c1876ed6de73a78877aeab8194c0b70ba3d4604"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.175623, -16.289853, -67.631844, -15.674135]
---

# Proyectos Modelo para el Área Rural del Municipio de La Paz

La estructuración y ocupación constituyen componentes fundamentales del Ordenamiento y Desarrollo para el área rural del Municipio de La Paz, este nuevo enfoque propone la proyección de vías que integren a todo el Municipio, conectando los centros poblados primarios de los distritos Zongo y Hampaturi con áreas urbanas consolidadas de la ciudad que permitirán la dinamización del flujo socioeconómico en toda la región, aprovechando las potencialidades y vocaciones de los sectores productivos, sociales y culturales del área rural. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:vias_proyectadas_ruralwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.175623, -16.289853, -67.631844, -15.674135]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_proyectadas_ruralwgs84`).
[^metadata]: Metadatos de geonode:vias_proyectadas_ruralwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_proyectadas_ruralwgs84/datapackage.json`).
