---
type: "Dataset"
title: "Ríos Principales del Estado Plurinacional de Bolivia (2015)"
description: "Información geoespacial de los ríos principales, muestra información sobre los cursos principales de agua superficial que existen en el territorio Boliviano; asimismo, muestra la hidrografía del país y la disponibilidad de agua para cada departamento y los afluentes que cursan por cada uno, dicha i…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/metadata.json"
    title: "Metadatos de geonode:rios_principales_13856f10 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos Principales del Estado Plurinacional de Bolivia (2015)"
    alt_label:
      - "geonode:rios_principales_13856f10"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24877655
      sha256: "f5b1b916c779a15ab4fa90b903bce457405dd5481493c48810765b57271a4536"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62376303
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1971231
      sha256: "2f497c25b91069645ec49380863f7cb25c4bcf0ac9ebbb8edeaa008d1effe9bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572442, -22.917637, -58.117274, -9.654146]
---

# Ríos Principales del Estado Plurinacional de Bolivia (2015)

Información geoespacial de los ríos principales, muestra información sobre los cursos principales de agua superficial que existen en el territorio Boliviano; asimismo, muestra la hidrografía del país y la disponibilidad de agua para cada departamento y los afluentes que cursan por cada uno, dicha información que fue producido por el Servicio Nacional de Hidrografia Naval, información actualizado hasta el año 2015.

## Ficha técnica

- **Capa original:** `geonode:rios_principales_13856f10`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 291
- **Extensión WGS84:** `[-69.572442, -22.917637, -58.117274, -9.654146]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_principales_13856f10`).
[^metadata]: Metadatos de geonode:rios_principales_13856f10 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_principales_13856f10/datapackage.json`).
