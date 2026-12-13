---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia (2020)"
description: "Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción, pavimento en construcción doble vía, ripio y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_2020_75f28380 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia (2020)"
    alt_label:
      - "geonode:red_vial_fundamental_2020_75f28380"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6699412
      sha256: "d84ad57bdf3fc408528b33a4a9e31f9f63d5156ca801da97a19c2c4397535e82"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15829198
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 423720
      sha256: "2ee040c9a3a06a34403e086c72927a51506791efd67463b20e06ade7ed5bdcd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594611, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia (2020)

Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción, pavimento en construcción doble vía, ripio y urbano), la longitud en kilómetros. Las carreteras que conforman parte de la Red Vial Fundamental son aquellas que cumplen con los requisitos técnico-legales descritos en el Decreto Supremo N° 25134 de 21 de agosto de 1998. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), al 7 de diciembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_2020_75f28380`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 252
- **Extensión WGS84:** `[-69.594611, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2020_75f28380`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_2020_75f28380 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2020_75f28380/datapackage.json`).
