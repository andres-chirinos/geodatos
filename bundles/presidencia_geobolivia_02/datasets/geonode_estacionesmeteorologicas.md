---
type: "Dataset"
title: "Mapa de estaciones meteorologicas de Bolivia - AASANA 2013"
description: "Este mapa presenta las instalaciones de estaciones meteorológicas controladas por la Administracion de Aeropuertos y Servicios Auxiliares a la Navegacion Aerea (AASANA), distribuidos en todo el territorio boliviano; destinadas a medir y registrar las diversas variables meteorológicas, las cuales so…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/metadata.json"
    title: "Metadatos de geonode:estacionesmeteorologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de estaciones meteorologicas de Bolivia - AASANA 2013"
    alt_label:
      - "geonode:estacionesmeteorologicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6099
      sha256: "9787cf830d85904d6ec13cacc682b5d4f5ea29c58289a0ceb65b4dea931e91fb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15977
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23243
      sha256: "f8ca903d878ecfda84671a63f8e798cf5223d616265561e12063225b7a3add83"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.416667, -22.766667, -57.816667, -10.816667]
---

# Mapa de estaciones meteorologicas de Bolivia - AASANA 2013

Este mapa presenta las instalaciones de estaciones meteorológicas controladas por la Administracion de Aeropuertos y Servicios Auxiliares a la Navegacion Aerea (AASANA), distribuidos en todo el territorio boliviano; destinadas a medir y registrar las diversas variables meteorológicas, las cuales son obtenidas mediante instrumentos de medición. Esta información es utilizada para la elaboración de predicciones meteorológicas en tiempo real, destinadas sobre todo al control de las condiciones de vuelo y tráfico aéreo. Elaborado por AASANA con datos actualizados a marzo de 2013.

## Ficha técnica

- **Capa original:** `geonode:estacionesmeteorologicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-69.416667, -22.766667, -57.816667, -10.816667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacionesmeteorologicas`).
[^metadata]: Metadatos de geonode:estacionesmeteorologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesmeteorologicas/datapackage.json`).
