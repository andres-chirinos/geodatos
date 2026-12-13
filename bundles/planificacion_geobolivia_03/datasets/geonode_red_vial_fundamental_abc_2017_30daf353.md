---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia (2017)"
description: "Red Vial Fundamental en el territorio nacional de la gestión 2017, la longitud se encuentra en kilómetros, los tipos son: Acceso, Carretera, Doble Vía, Retornos y Rotonda. La rodadura la componen: En definición (Carreteras cuyo eje aún no esta consolidado), Pavimentada (Carretera asfaltada), Pavime…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_abc_2017_30daf353 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia (2017)"
    alt_label:
      - "geonode:red_vial_fundamental_abc_2017_30daf353"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9576030
      sha256: "9022ce312a1613b27b61fa365d17d755844d5f8c3ce8b9d1f4ad27dde7978bde"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22947018
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 677752
      sha256: "13724d93b6bf8fc18d3fe4cf4cf22bd3780a0f4a3f06ddde3e5b0d4edf537e8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594858, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia (2017)

Red Vial Fundamental en el territorio nacional de la gestión 2017, la longitud se encuentra en kilómetros, los tipos son: Acceso, Carretera, Doble Vía, Retornos y Rotonda. La rodadura la componen: En definición (Carreteras cuyo eje aún no esta consolidado), Pavimentada (Carretera asfaltada), Pavimento en construcción (Carreteras en proceso de pavimentación), Ripio (Carreteras de tierra). Esta comprendida por carreteras cuando cumplen una o más de las siguientes funciones: Vinculan las capitales políticas de los departamentos o permiten la vinculación de carácter internacional conectándose con las carreteras principales existentes de los países limítrofes, o conectan en los puntos adecuados dos o más carreteras de Red Fundamental, o cumplen con las condiciones de protección ambiental. Las carreteras que conforman parte de la Red Vial Fundamental son aquellas que cumplen con los requisitos técnico-legales descritos en el Decreto Supremo N° 25134 de 21 de agosto de 1998. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), actualizado hasta el año 2017.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_abc_2017_30daf353`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 368
- **Extensión WGS84:** `[-69.594858, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_abc_2017_30daf353`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_abc_2017_30daf353 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_abc_2017_30daf353/datapackage.json`).
