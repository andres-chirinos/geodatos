---
type: "Dataset"
title: "Población por Necesidades Básicas Satisfechas según Distrito_ Anuario Estadístico 2018"
description: "El mapa presenta información de las necesidades básicas satisfechas de la población según distrito, este índice refleja el porcentaje de la población que cubre y satisface sus necesidades básicas (Vivienda, Educación, Economía, etc.) . Elaborado por la Dirección de Investigación e Información Munic…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/metadata.json"
    title: "Metadatos de geonode:poblacion_segun_necesidades_basicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población por Necesidades Básicas Satisfechas según Distrito_ Anuario Estadístico 2018"
    alt_label:
      - "geonode:poblacion_segun_necesidades_basicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 164477
      sha256: "218b4fb887e1e0e9aa2962a62b67411850eb9f20973af8875d1d61f9987ed33f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 465888
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54484
      sha256: "8a1fcc63566afc74c662a547f368f2f5e7d37529dcf8f0e6ba7d6b96a2cd0204"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Población por Necesidades Básicas Satisfechas según Distrito_ Anuario Estadístico 2018

El mapa presenta información de las necesidades básicas satisfechas de la población según distrito, este índice refleja el porcentaje de la población que cubre y satisface sus necesidades básicas (Vivienda, Educación, Economía, etc.) . Elaborado por la Dirección de Investigación e Información Municipal. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:poblacion_segun_necesidades_basicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblacion_segun_necesidades_basicas`).
[^metadata]: Metadatos de geonode:poblacion_segun_necesidades_basicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblacion_segun_necesidades_basicas/datapackage.json`).
