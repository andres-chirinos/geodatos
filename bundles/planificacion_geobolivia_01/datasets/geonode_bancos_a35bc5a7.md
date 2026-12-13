---
type: "Dataset"
title: "Ubicación de bancos en Bolivia (2012)"
description: "Información geoespacial de la distribución espacial de los puntos de atención de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/metadata.json"
    title: "Metadatos de geonode:bancos_a35bc5a7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de bancos en Bolivia (2012)"
    alt_label:
      - "geonode:bancos_a35bc5a7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 110141
      sha256: "b36c5234b81d3654783d2beb76a4f1cb23905c9d5021b38f3c3365c9d4433321"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 949517
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40592
      sha256: "ea9a1ae285710df0afb2e09b81c163a6e14a86c1bf4703d751bcc497730147ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.734172, -57.708011, -10.808228]
---

# Ubicación de bancos en Bolivia (2012)

Información geoespacial de la distribución espacial de los puntos de atención de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:bancos_a35bc5a7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2444
- **Extensión WGS84:** `[-69.448425, -22.734172, -57.708011, -10.808228]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bancos_a35bc5a7`).
[^metadata]: Metadatos de geonode:bancos_a35bc5a7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bancos_a35bc5a7/datapackage.json`).
