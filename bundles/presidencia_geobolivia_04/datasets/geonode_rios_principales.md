---
type: "Dataset"
title: "Ríos Principales del Estado Plurinacional de Bolivia 2016"
description: "El mapa de rios principales muestra informacion sobre los cursos principales de agua superficial que existen en el territorio Boliviano, muestra la hidrografia el pais y la disponibilidad de agua para cada departamento y los afluentes que cursan por cada uno, dicha información que fue producido por…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_principales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_principales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/metadata.json"
    title: "Metadatos de geonode:rios_principales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos Principales del Estado Plurinacional de Bolivia 2016"
    alt_label:
      - "geonode:rios_principales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios_principales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_principales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26986893
      sha256: "4720ca5f6e0ba1962c47da534b040e4928cfe83b846d867413fb0f0958cc0c25"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_principales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66932567
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_principales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1971214
      sha256: "87fe8b4ad1d9b1cfbed4f0090395888b19facbccd57a7f68f265634d0edab638"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572442, -22.917637, -58.117274, -9.654146]
---

# Ríos Principales del Estado Plurinacional de Bolivia 2016

El mapa de rios principales muestra informacion sobre los cursos principales de agua superficial que existen en el territorio Boliviano, muestra la hidrografia el pais y la disponibilidad de agua para cada departamento y los afluentes que cursan por cada uno, dicha información que fue producido por el Servicio Nacional de Hidrografia Naval, información actualizado hasta el año 2015.

## Ficha técnica

- **Capa original:** `geonode:rios_principales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios_principales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_principales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 291
- **Extensión WGS84:** `[-69.572442, -22.917637, -58.117274, -9.654146]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_principales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_principales`).
[^metadata]: Metadatos de geonode:rios_principales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_principales/datapackage.json`).
