---
type: "Dataset"
title: "Riesgo por helada del Municipio de Coro Coro (2012)"
description: "Información geoespacial respecto a los riesgos agroclimáticos del territorio municipal de Coro Coro, en base a un análisis conjunto de vulnerabilidades por exposición física a heladas que es un análisis y cruce de la información de alturas y pendientes, en conjunción con áreas de amenaza de heladas…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/metadata.json"
    title: "Metadatos de geonode:riesgo_helada_corocoro_ed26bc32 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo por helada del Municipio de Coro Coro (2012)"
    alt_label:
      - "geonode:riesgo_helada_corocoro_ed26bc32"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 160940
      sha256: "28069e2bce3af7a619737f38f1f42954197a6831508463b7f262a7f7389160ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 540986
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79662
      sha256: "47d6cb44c6437d4de1a813961a8b1e8b54946afd2e797b5c027bc8004ee6a9a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.745052, -17.352645, -68.088512, -17.009277]
---

# Riesgo por helada del Municipio de Coro Coro (2012)

Información geoespacial respecto a los riesgos agroclimáticos del territorio municipal de Coro Coro, en base a un análisis conjunto de vulnerabilidades por exposición física a heladas que es un análisis y cruce de la información de alturas y pendientes, en conjunción con áreas de amenaza de heladas fruto de lo anterior, se realiza el cruce entre amenazas y vulnerabilidades que dan como resultado el mapa de riesgos por heladas, que expresa la mayor o menor cuantía del riesgo en términos de la influencia de la amenaza o la vulnerabilidad que contiene. Elaborado por el programa de Promoción de la Sustentabilidad y Conocimientos Compartidos - PROSUCO con intervención del Programa de Reducción de Riesgos y Desastres PRRD III componente 2, en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:riesgo_helada_corocoro_ed26bc32`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 190
- **Extensión WGS84:** `[-68.745052, -17.352645, -68.088512, -17.009277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_helada_corocoro_ed26bc32`).
[^metadata]: Metadatos de geonode:riesgo_helada_corocoro_ed26bc32 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_helada_corocoro_ed26bc32/datapackage.json`).
