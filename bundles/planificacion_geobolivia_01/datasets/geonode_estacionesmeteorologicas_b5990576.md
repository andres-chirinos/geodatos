---
type: "Dataset"
title: "Estaciones meteorológicas de Bolivia - AASANA (2013)"
description: "Información geoespacial de las instalaciones de estaciones meteorológicas controladas por la Administracion de Aeropuertos y Servicios Auxiliares a la Navegacion Aerea (AASANA), distribuidos en todo el territorio boliviano; destinadas a medir y registrar las diversas variables meteorológicas, las c…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/metadata.json"
    title: "Metadatos de geonode:estacionesmeteorologicas_b5990576 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones meteorológicas de Bolivia - AASANA (2013)"
    alt_label:
      - "geonode:estacionesmeteorologicas_b5990576"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6066
      sha256: "a33a6f862b4d5b5b262663bcde179465897b6e7516878acd176e7276f114fa70"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16488
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23297
      sha256: "b2e6a8550fc3dd11027584007dcfd7c65428188d1cda8c4a03f3aea00babbb74"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.416667, -22.766667, -57.816667, -10.816667]
---

# Estaciones meteorológicas de Bolivia - AASANA (2013)

Información geoespacial de las instalaciones de estaciones meteorológicas controladas por la Administracion de Aeropuertos y Servicios Auxiliares a la Navegacion Aerea (AASANA), distribuidos en todo el territorio boliviano; destinadas a medir y registrar las diversas variables meteorológicas, las cuales son obtenidas mediante instrumentos de medición. Esta información es utilizada para la elaboración de predicciones meteorológicas en tiempo real, destinadas sobre todo al control de las condiciones de vuelo y tráfico aéreo. Elaborado por AASANA con datos actualizados a marzo de 2013.

## Ficha técnica

- **Capa original:** `geonode:estacionesmeteorologicas_b5990576`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-69.416667, -22.766667, -57.816667, -10.816667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesmeteorologicas_b5990576`).
[^metadata]: Metadatos de geonode:estacionesmeteorologicas_b5990576 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesmeteorologicas_b5990576/datapackage.json`).
