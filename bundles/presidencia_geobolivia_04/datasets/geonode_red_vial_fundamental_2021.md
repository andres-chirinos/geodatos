---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia_ 2021"
description: "Se muestra el sistema nacional de carreteras Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia_ 2021"
    alt_label:
      - "geonode:red_vial_fundamental_2021"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8128198
      sha256: "469dd51f8de0bd5b3eb614772f2947d7529a535e2206d0bb53978ed15cee2fc5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16275766
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 431190
      sha256: "7cdc77eaf2fc8a33cf8dbca777976b8245615acc370db4e67c5a3f7970f08d5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594611, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia_ 2021

Se muestra el sistema nacional de carreteras Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción, pavimento en construcción doble vía, ripio y urbano), la longitud en metros. Las carreteras que conforman parte de la Red Vial Fundamental son aquellas que cumplen con los requisitos técnico-legales descritos en el Decreto Supremo N° 25134 de 21 de agosto de 1998. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), dato que corresponde a la gestión 2021.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_2021`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 340
- **Extensión WGS84:** `[-69.594611, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2021`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2021/datapackage.json`).
