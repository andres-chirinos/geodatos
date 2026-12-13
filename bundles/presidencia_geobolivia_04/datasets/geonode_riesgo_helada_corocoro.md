---
type: "Dataset"
title: "Mapa de riesgo por helada del Municipio de Coro Coro_ 2012"
description: "El mapa presenta información respecto a los riesgos agroclimáticos del territorio municipal de Coro Coro, en base a un análisis conjunto de vulnerabilidades por exposición física a heladas que es un análisis y cruce de la información de alturas y pendientes, en conjunción con áreas de amenaza de he…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/metadata.json"
    title: "Metadatos de geonode:riesgo_helada_corocoro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de riesgo por helada del Municipio de Coro Coro_ 2012"
    alt_label:
      - "geonode:riesgo_helada_corocoro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 177971
      sha256: "aad3df625cded667854f14ac7f1dfc8efcdb7523ff6868bc4aa4d43c8d93047f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 537857
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79649
      sha256: "a3542b779196e08fbe2f9a819ba74f9816cfe5391d3b44e648e60ca1615ecfb9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.745052, -17.352645, -68.088512, -17.009277]
---

# Mapa de riesgo por helada del Municipio de Coro Coro_ 2012

El mapa presenta información respecto a los riesgos agroclimáticos del territorio municipal de Coro Coro, en base a un análisis conjunto de vulnerabilidades por exposición física a heladas que es un análisis y cruce de la información de alturas y pendientes, en conjunción con áreas de amenaza de heladas fruto de lo anterior, se realiza el cruce entre amenazas y vulnerabilidades que dan como resultado el mapa de riesgos por heladas, que expresa la mayor o menor cuantía del riesgo en términos de la influencia de la amenaza o la vulnerabilidad que contiene. Elaborado por el programa de Promoción de la Sustentabilidad y Conocimientos Compartidos - PROSUCO con intervención del Programa de Reducción de Riesgos y Desastres PRRD III componente 2, en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:riesgo_helada_corocoro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 190
- **Extensión WGS84:** `[-68.745052, -17.352645, -68.088512, -17.009277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_helada_corocoro`).
[^metadata]: Metadatos de geonode:riesgo_helada_corocoro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_helada_corocoro/datapackage.json`).
