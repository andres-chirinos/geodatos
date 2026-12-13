---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia (2021)"
description: "Se muestra el sistema nacional de carreteras Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_2021_26288259 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia (2021)"
    alt_label:
      - "geonode:red_vial_fundamental_2021_26288259"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6876111
      sha256: "435032a760d493514925208b3275fb40666b7519f538478d9118c5799da98f91"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16280758
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 431190
      sha256: "7cdc77eaf2fc8a33cf8dbca777976b8245615acc370db4e67c5a3f7970f08d5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594611, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia (2021)

Se muestra el sistema nacional de carreteras Red Vial Fundamental en el territorio nacional, la información que contiene la capa es: El nombre de la población que integra la vía, el tramo, la ruta, los tipos de rodadura (En definición, pavimentada, pavimentada doble vía, pavimento en construcción, pavimento en construcción doble vía, ripio y urbano), la longitud en metros. Las carreteras que conforman parte de la Red Vial Fundamental son aquellas que cumplen con los requisitos técnico-legales descritos en el Decreto Supremo N° 25134 de 21 de agosto de 1998. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), dato que corresponde a la gestión 2021.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_2021_26288259`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 340
- **Extensión WGS84:** `[-69.594611, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_2021_26288259`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_2021_26288259 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_2021_26288259/datapackage.json`).
