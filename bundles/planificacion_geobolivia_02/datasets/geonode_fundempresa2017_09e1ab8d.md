---
type: "Dataset"
title: "Oficinas de Fundempresa a Nivel Nacional Bolivia (2017)"
description: "Información geoespacial de las oficinas de Fundempresa muestra todas las oficinas geo localizadas en el territorio nacional. Fundempresa es una fundación sin fines de lucro que apoya al desarrollo empresarial y opera el Registro de Comercio de Bolivia, brindando un servicio eficiente a los empresar…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/metadata.json"
    title: "Metadatos de geonode:fundempresa2017_09e1ab8d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oficinas de Fundempresa a Nivel Nacional Bolivia (2017)"
    alt_label:
      - "geonode:fundempresa2017_09e1ab8d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5135
      sha256: "21a4fad9ce413f01ce4ac4fabdbaf9b4b9a6d8d6d03ab7b3a74e5e0a6b07f125"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7365
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19830
      sha256: "8e43110309ad4784fc0906373554694af217a6a7c3628e2dd5638a2f7e466e02"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.77113, -22.01473, -63.13385, -11.00024]
---

# Oficinas de Fundempresa a Nivel Nacional Bolivia (2017)

Información geoespacial de las oficinas de Fundempresa muestra todas las oficinas geo localizadas en el territorio nacional. Fundempresa es una fundación sin fines de lucro que apoya al desarrollo empresarial y opera el Registro de Comercio de Bolivia, brindando un servicio eficiente a los empresarios y al Estado, orientada a la mejora continua. Dato actualizado hasta julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:fundempresa2017_09e1ab8d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.77113, -22.01473, -63.13385, -11.00024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fundempresa2017_09e1ab8d`).
[^metadata]: Metadatos de geonode:fundempresa2017_09e1ab8d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fundempresa2017_09e1ab8d/datapackage.json`).
