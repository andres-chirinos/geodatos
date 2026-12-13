---
type: "Dataset"
title: "Mapa Insuficientes Espacios en la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "Existe insuficiencias espacios en la vivienda, cuando el espacio donde viven más de cinco personas por cada dos dormitorios, no cuenta con al menos una habitación adicional para comedor o sala y/o no tiene un cuarto especial para cocinar. De esta manera en promedio 57 de cada 100 hogares en la Regi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_espaciovivienda_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Insuficientes Espacios en la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_espaciovivienda_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 119841
      sha256: "209abd12284f0c4fbf4add906a94a2c538c6794a63349e9cf8cf9defbe5e357a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287780
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63794
      sha256: "186e28d7ab15d84cfd23b2f446b937c31f6465484c8bde98c479c0d627489beb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Mapa Insuficientes Espacios en la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia 2017

Existe insuficiencias espacios en la vivienda, cuando el espacio donde viven más de cinco personas por cada dos dormitorios, no cuenta con al menos una habitación adicional para comedor o sala y/o no tiene un cuarto especial para cocinar.  De esta manera en promedio 57 de cada 100 hogares en la Región Metropolitana del Departamento de La Paz, presentan espacios insuficientes es decir, que viven hacinados o no cuentan con habitaciones suficientes para comedor o sala y/o cocina.  El Municipio de Laja (62,8%) presenta la mayor proporción de hogares con insuficientes espacios en la vivienda.  Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_espaciovivienda_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_espaciovivienda_lpz`).
[^metadata]: Metadatos de geonode:metropoli_espaciovivienda_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_espaciovivienda_lpz/datapackage.json`).
