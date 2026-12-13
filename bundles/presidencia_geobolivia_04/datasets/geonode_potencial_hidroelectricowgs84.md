---
type: "Dataset"
title: "Mapa Potencial de Hidroelectricas del Municipio de La Paz"
description: "El mapa presenta información espacial de las caracteristicas de las hidroelectricas, renovable ya que no agota la fuente primaria, el agua después de ser utilizada es devuelta al cauce del rio. También es una energía limpia ya que no produce sustancias contaminantes de ningún tipo. Se trata de una…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/metadata.json"
    title: "Metadatos de geonode:potencial_hidroelectricowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Potencial de Hidroelectricas del Municipio de La Paz"
    alt_label:
      - "geonode:potencial_hidroelectricowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11971
      sha256: "78f9d776df43bb69c03549a9171386784b086c3a103d999b85e2c53b48d04a66"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28278
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30144
      sha256: "05866dc1232fb1e729dd2b885caa609917d4a054df346385797bfc46d55d749e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20693, -16.316045, -67.956835, -16.038583]
---

# Mapa Potencial de Hidroelectricas del Municipio de La Paz

El mapa presenta información espacial de las caracteristicas de las hidroelectricas, renovable ya que no agota la fuente primaria, el agua después de ser utilizada es devuelta al cauce del rio. También es una energía limpia ya que no produce sustancias contaminantes de ningún tipo. Se trata de una energía de alto rendimiento energético, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:potencial_hidroelectricowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-68.20693, -16.316045, -67.956835, -16.038583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_hidroelectricowgs84`).
[^metadata]: Metadatos de geonode:potencial_hidroelectricowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_hidroelectricowgs84/datapackage.json`).
