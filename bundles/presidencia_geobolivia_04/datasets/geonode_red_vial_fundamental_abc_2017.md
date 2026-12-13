---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia 2017"
description: "El mapa muestra la Red Vial Fundamental en el territorio nacional, la longitud se encuentra en kilómetros, los tipos son: Acceso, Carretera, Doble Vía, Retornos y Rotonda. La rodadura la componen: En definición (Carreteras cuyo eje aún no esta consolidado), Pavimentada (Carretera asfaltada), Pavime…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_abc_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia 2017"
    alt_label:
      - "geonode:red_vial_fundamental_abc_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14693152
      sha256: "5a16ed834eda2e25c73d712171f52919b9df6ea331ba569fa8033dd428f17f4a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29927043
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 677819
      sha256: "ef410a86ea1a45e48593bfc852ddfe10ff3dbc705d3ca75bb0387e8d3f9a1109"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594858, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia 2017

El mapa muestra la Red Vial Fundamental en el territorio nacional, la longitud se encuentra en kilómetros, los tipos son: Acceso, Carretera, Doble Vía, Retornos y Rotonda. La rodadura la componen: En definición (Carreteras cuyo eje aún no esta consolidado), Pavimentada (Carretera asfaltada), Pavimento en construcción (Carreteras en proceso de pavimentación), Ripio (Carreteras de tierra). Esta comprendida por carreteras cuando cumplen una o más de las siguientes funciones: Vinculan las capitales políticas de los departamentos o permiten la vinculación de carácter internacional conectándose con las carreteras principales existentes de los países limítrofes, o conectan en los puntos adecuados dos o más carreteras de Red Fundamental, o cumplen con las condiciones de protección ambiental. Las carreteras que conforman parte de la Red Vial Fundamental son aquellas que cumplen con los requisitos técnico-legales descritos en el Decreto Supremo N° 25134 de 21 de agosto de 1998. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), actualizado hasta el año 2017.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_abc_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 368
- **Extensión WGS84:** `[-69.594858, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_fundamental_abc_2017`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_abc_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_fundamental_abc_2017/datapackage.json`).
