---
type: "Dataset"
title: "Red hidrométrica del Servicio Nacional de Hidrografía Naval Bolivia (2012)"
description: "Información geoespacial que muestra la ubicación de las Estaciones Hidrométricas con las que cuenta el Servicio Nacional de Hidrografía Naval SNHN institución dependiente del Ministerio de Defensa de Bolivia. Una estación hidrométrica es una estación en la cual se obtienen datos sobre el agua de rí…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/metadata.json"
    title: "Metadatos de geonode:red_hidrometrica_snhn_05239b21 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red hidrométrica del Servicio Nacional de Hidrografía Naval Bolivia (2012)"
    alt_label:
      - "geonode:red_hidrometrica_snhn_05239b21"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9822
      sha256: "a896eaee5d9e6e55acbc630fefa90b722ccce6e0eec1fb445d0988b4cac9f97f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23988
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29967
      sha256: "866f4472ec27369a3aca7e0b3ff57eafe74243c2d0e49f1efa7b95e5100b6fa1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.24667, -22.73149, -57.59779, -9.67206]
---

# Red hidrométrica del Servicio Nacional de Hidrografía Naval Bolivia (2012)

Información geoespacial que muestra la ubicación de las Estaciones Hidrométricas con las que cuenta el Servicio Nacional de Hidrografía Naval SNHN institución dependiente del Ministerio de Defensa de Bolivia. Una estación hidrométrica es una estación en la cual se obtienen datos sobre el agua de ríos lagos o embalses referidos a uno o más de los elementos siguientes: nivel caudal transporte y depósito de los sedimentos temperatura del agua y otras propiedades físicas del agua como ser las características de una capa de hielo y las propiedades químicas del agua.

## Ficha técnica

- **Capa original:** `geonode:red_hidrometrica_snhn_05239b21`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.24667, -22.73149, -57.59779, -9.67206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrometrica_snhn_05239b21`).
[^metadata]: Metadatos de geonode:red_hidrometrica_snhn_05239b21 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrometrica_snhn_05239b21/datapackage.json`).
