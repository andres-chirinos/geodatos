---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia_ 2020"
description: "El mapa muestra la Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción, pavimento en construcción…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia_ 2020"
    alt_label:
      - "geonode:red_vial_fundamental_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7910675
      sha256: "a7654c9cbbc55f47c41e89f9987f0fa79d8a31fba4581c8ec4a38506e6071e4f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15825526
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 423720
      sha256: "2ee040c9a3a06a34403e086c72927a51506791efd67463b20e06ade7ed5bdcd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594611, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia_ 2020

El mapa muestra la Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción, pavimento en construcción doble vía, ripio y urbano), la longitud en kilómetros. Las carreteras que conforman parte de la Red Vial Fundamental son aquellas que cumplen con los requisitos técnico-legales descritos en el Decreto Supremo N° 25134 de 21 de agosto de 1998. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), al 7 de diciembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 252
- **Extensión WGS84:** `[-69.594611, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_2020`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_2020/datapackage.json`).
