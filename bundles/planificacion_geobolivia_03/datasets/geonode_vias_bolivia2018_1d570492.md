---
type: "Dataset"
title: "Ubicación de Retenes de Peaje y Pesaje en Bolivia (2018)"
description: "Información geoespacial de las localizaciones de las estaciones de Peaje, Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2018. Muestra también el sistema de cobro en cada estación."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/metadata.json"
    title: "Metadatos de geonode:vias_bolivia2018_1d570492 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Retenes de Peaje y Pesaje en Bolivia (2018)"
    alt_label:
      - "geonode:vias_bolivia2018_1d570492"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10995
      sha256: "212239575fe5ef70df082fc1165f149dd122ea579846e63733ea13692ea150f1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43091
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32086
      sha256: "3b3cfebc6d3cce3a2f225dcf3812ea3db62c20809b2e95fdfca8467c52e8db49"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005334, -22.726211, -57.880514, -11.010624]
---

# Ubicación de Retenes de Peaje y Pesaje en Bolivia (2018)

Información geoespacial de las localizaciones de las estaciones de Peaje, Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2018. Muestra también el sistema de cobro en cada estación.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia2018_1d570492`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 136
- **Extensión WGS84:** `[-69.005334, -22.726211, -57.880514, -11.010624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2018_1d570492`).
[^metadata]: Metadatos de geonode:vias_bolivia2018_1d570492 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2018_1d570492/datapackage.json`).
