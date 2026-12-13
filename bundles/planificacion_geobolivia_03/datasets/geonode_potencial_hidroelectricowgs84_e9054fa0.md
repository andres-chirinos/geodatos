---
type: "Dataset"
title: "Potencial de Hidroeléctricas del Municipio de La Paz"
description: "Información geoespacial de las caracteristicas de las hidroelectricas, renovable ya que no agota la fuente primaria, el agua después de ser utilizada es devuelta al cauce del rio. También es una energía limpia ya que no produce sustancias contaminantes de ningún tipo. Se trata de una energía de alt…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/metadata.json"
    title: "Metadatos de geonode:potencial_hidroelectricowgs84_e9054fa0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencial de Hidroeléctricas del Municipio de La Paz"
    alt_label:
      - "geonode:potencial_hidroelectricowgs84_e9054fa0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10953
      sha256: "8ce35e0a62657b4eb999cc7a2e17a7da328d9e4c61c897f59da554016e3b46eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28619
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30144
      sha256: "05866dc1232fb1e729dd2b885caa609917d4a054df346385797bfc46d55d749e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20693, -16.316045, -67.956835, -16.038583]
---

# Potencial de Hidroeléctricas del Municipio de La Paz

Información geoespacial de las caracteristicas de las hidroelectricas, renovable ya que no agota la fuente primaria, el agua después de ser utilizada es devuelta al cauce del rio. También es una energía limpia ya que no produce sustancias contaminantes de ningún tipo. Se trata de una energía de alto rendimiento energético, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:potencial_hidroelectricowgs84_e9054fa0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-68.20693, -16.316045, -67.956835, -16.038583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidroelectricowgs84_e9054fa0`).
[^metadata]: Metadatos de geonode:potencial_hidroelectricowgs84_e9054fa0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidroelectricowgs84_e9054fa0/datapackage.json`).
