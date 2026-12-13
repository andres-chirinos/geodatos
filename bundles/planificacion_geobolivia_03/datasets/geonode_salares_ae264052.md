---
type: "Dataset"
title: "Salares del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial del conjunto de salares en el territorio boliviano, información actualizada por el Instituto Geográfico Militar Servicio Nacional de Hidrografia Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/metadata.json"
    title: "Metadatos de geonode:salares_ae264052 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salares del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:salares_ae264052"
      - "geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 123426
      sha256: "bc148b2feddfac62a3f98bb57451bd6104d161734f41d4591b3d0060cce946b0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 306796
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76381
      sha256: "9834d5716cb29728e03e0242c19eb8f236f8740c007d9fa4c4bcdf547bf6b73e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.944861, -22.590067, -66.849051, -18.374954]
---

# Salares del Estado Plurinacional de Bolivia (2016)

Información geoespacial del conjunto de salares en el territorio boliviano, información actualizada por el Instituto Geográfico Militar Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `geonode:salares_ae264052`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.944861, -22.590067, -66.849051, -18.374954]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_salares_ae264052`).
[^metadata]: Metadatos de geonode:salares_ae264052 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salares_ae264052/datapackage.json`).
