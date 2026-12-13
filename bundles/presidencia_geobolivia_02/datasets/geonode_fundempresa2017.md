---
type: "Dataset"
title: "Oficinas de Fundempresa a Nivel Nacional Bolivia, 2017"
description: "Este mapa de oficinas de Fundempresa muestra todas las oficinas geo localizadas en el territorio nacional. Fundempresa es una fundación sin fines de lucro que apoya al desarrollo empresarial y opera el Registro de Comercio de Bolivia, brindando un servicio eficiente a los empresarios y al Estado, o…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/metadata.json"
    title: "Metadatos de geonode:fundempresa2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oficinas de Fundempresa a Nivel Nacional Bolivia, 2017"
    alt_label:
      - "geonode:fundempresa2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5019
      sha256: "134182ee5d10c85baf1aa5eaa897125266cef997beab8024d188e7d422dd1041"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7094
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19830
      sha256: "8e43110309ad4784fc0906373554694af217a6a7c3628e2dd5638a2f7e466e02"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.77113, -22.01473, -63.13385, -11.00024]
---

# Oficinas de Fundempresa a Nivel Nacional Bolivia, 2017

Este mapa de oficinas de Fundempresa  muestra todas las oficinas geo localizadas en el territorio nacional. Fundempresa es una fundación sin fines de lucro que apoya al desarrollo empresarial y opera el Registro de Comercio de Bolivia, brindando un servicio eficiente a los empresarios y al Estado, orientada a la mejora continua. Dato actualizado hasta julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:fundempresa2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.77113, -22.01473, -63.13385, -11.00024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fundempresa2017`).
[^metadata]: Metadatos de geonode:fundempresa2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fundempresa2017/datapackage.json`).
