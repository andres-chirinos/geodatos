---
type: "Dataset"
title: "Población por Necesidades Básicas Satisfechas según Distrito, Anuario Estadístico (2018)"
description: "Información geoespacial de las necesidades básicas satisfechas de la población según distrito, este índice refleja el porcentaje de la población que cubre y satisface sus necesidades básicas (Vivienda, Educación, Economía, etc.) . Elaborado por la Dirección de Investigación e Información Municipal.…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/metadata.json"
    title: "Metadatos de geonode:poblacion_segun_necesidades_basicas_ef405660 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población por Necesidades Básicas Satisfechas según Distrito, Anuario Estadístico (2018)"
    alt_label:
      - "geonode:poblacion_segun_necesidades_basicas_ef405660"
      - "geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 155696
      sha256: "e438e4ae97b9573fa3acf215af68cdb9e0b7af64878dd1dcff2e9c774e753cf6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 466003
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54484
      sha256: "8a1fcc63566afc74c662a547f368f2f5e7d37529dcf8f0e6ba7d6b96a2cd0204"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Población por Necesidades Básicas Satisfechas según Distrito, Anuario Estadístico (2018)

Información geoespacial de las necesidades básicas satisfechas de la población según distrito, este índice refleja el porcentaje de la población que cubre y satisface sus necesidades básicas (Vivienda, Educación, Economía, etc.) . Elaborado por la Dirección de Investigación e Información Municipal. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:poblacion_segun_necesidades_basicas_ef405660`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblacion_segun_necesidades_basicas_ef405660`).
[^metadata]: Metadatos de geonode:poblacion_segun_necesidades_basicas_ef405660 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblacion_segun_necesidades_basicas_ef405660/datapackage.json`).
