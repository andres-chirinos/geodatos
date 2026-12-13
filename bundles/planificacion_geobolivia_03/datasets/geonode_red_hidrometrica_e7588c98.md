---
type: "Dataset"
title: "Red Hidrométrica del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial de la red hidrométrica del territorio boliviano,son estaciones que miden la profundidad y velocidad del agua, información actualizada por el Instituto Geografico Militar Servicio Nacional de Hidrografía Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/metadata.json"
    title: "Metadatos de geonode:red_hidrometrica_e7588c98 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Hidrométrica del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:red_hidrometrica_e7588c98"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10525
      sha256: "acb6c05847ad8dd095f093c07711b7c1865326753ac13c709fec5caca2263acc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27704
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30439
      sha256: "b79bf99c1458e5bb22d841e0b2176c203e8cb01846c7c64a7b9ebde79b45debd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.247352, -22.730145, -57.505773, -9.704083]
---

# Red Hidrométrica del Estado Plurinacional de Bolivia (2016)

Información geoespacial de la red hidrométrica del territorio boliviano,son estaciones que miden la profundidad y velocidad del agua, información actualizada por el Instituto Geografico Militar Servicio Nacional de Hidrografía Naval.

## Ficha técnica

- **Capa original:** `geonode:red_hidrometrica_e7588c98`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-69.247352, -22.730145, -57.505773, -9.704083]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_e7588c98`).
[^metadata]: Metadatos de geonode:red_hidrometrica_e7588c98 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_e7588c98/datapackage.json`).
