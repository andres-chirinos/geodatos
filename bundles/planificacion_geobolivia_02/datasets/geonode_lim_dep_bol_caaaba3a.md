---
type: "Dataset"
title: "Límite Departamentos de Bolivia - Sistema TDPS"
description: "Representa el límite departamental de manera referencial de los departamentos que se encuentran dentro del Sistema Hídrico TDPS."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/metadata.json"
    title: "Metadatos de geonode:lim_dep_bol_caaaba3a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite Departamentos de Bolivia - Sistema TDPS"
    alt_label:
      - "geonode:lim_dep_bol_caaaba3a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1811329
      sha256: "01621019db4f3965643278076a6bd845e00f25158a5477615a2487894fde7eac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3608726
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110052
      sha256: "86caa2294abf686ccf47ac05b9f003963cc9614693267ca59bb8b33fd4b46004"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -64.714381, -11.839696]
---

# Límite Departamentos de Bolivia - Sistema TDPS

Representa el límite departamental de manera referencial de los departamentos que se encuentran dentro del Sistema Hídrico TDPS.

## Ficha técnica

- **Capa original:** `geonode:lim_dep_bol_caaaba3a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.644931, -22.898048, -64.714381, -11.839696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lim_dep_bol_caaaba3a`).
[^metadata]: Metadatos de geonode:lim_dep_bol_caaaba3a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_dep_bol_caaaba3a/datapackage.json`).
