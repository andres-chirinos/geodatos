---
type: "Dataset"
title: "Insuficientes Espacios en la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Existe insuficiencias espacios en la vivienda, cuando el espacio donde viven más de cinco personas por cada dos dormitorios, no cuenta con al menos una habitación adicional para comedor o sala y/o no tiene un cuarto especial para cocinar. De esta manera en promedio 57 de cada 100 hogares en la Regi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/metadata.json"
    title: "Metadatos de geonode:metropoli_espaciovivienda_lpz_08b00385 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Insuficientes Espacios en la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_espaciovivienda_lpz_08b00385"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96234
      sha256: "ec51e3e513af7cda78729629871b0d5199a3cbc958063d1d03e5869710e6f24c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287884
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63794
      sha256: "186e28d7ab15d84cfd23b2f446b937c31f6465484c8bde98c479c0d627489beb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Insuficientes Espacios en la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Existe insuficiencias espacios en la vivienda, cuando el espacio donde viven más de cinco personas por cada dos dormitorios, no cuenta con al menos una habitación adicional para comedor o sala y/o no tiene un cuarto especial para cocinar. De esta manera en promedio 57 de cada 100 hogares en la Región Metropolitana del Departamento de La Paz, presentan espacios insuficientes es decir, que viven hacinados o no cuentan con habitaciones suficientes para comedor o sala y/o cocina. El Municipio de Laja (62,8%) presenta la mayor proporción de hogares con insuficientes espacios en la vivienda. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_espaciovivienda_lpz_08b00385`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_espaciovivienda_lpz_08b00385`).
[^metadata]: Metadatos de geonode:metropoli_espaciovivienda_lpz_08b00385 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_espaciovivienda_lpz_08b00385/datapackage.json`).
