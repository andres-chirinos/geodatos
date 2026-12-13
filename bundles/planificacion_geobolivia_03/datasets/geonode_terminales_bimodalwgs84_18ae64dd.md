---
type: "Dataset"
title: "Terminales Bimodal en el Municipio de La Paz (2013)"
description: "Información geoespacial de la localización de las terminales Bimodal en la ciudad de La Paz, proyecto del municipio de La Paz. El Gobierno Municipal de La Paz ampliará la Terminal de Buses interdepartamental e internacional con la construcción de una estructura para 19 carriles e igual número de ca…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/metadata.json"
    title: "Metadatos de geonode:terminales_bimodalwgs84_18ae64dd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Terminales Bimodal en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:terminales_bimodalwgs84_18ae64dd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2274
      sha256: "53c47e89480f79cf9b1fcb2653cd1c6e469d7cc128a90c50716feb642d97750e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1726
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17109
      sha256: "a32a81abfd18727dc38a835531ec9835cac54049b7c4c09e1bb0956fd72b98ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145257, -16.538454, -68.087414, -16.491318]
---

# Terminales Bimodal en el Municipio de La Paz (2013)

Información geoespacial de la localización de las terminales Bimodal en la ciudad de La Paz, proyecto del municipio de La Paz. El Gobierno Municipal de La Paz ampliará la Terminal de Buses interdepartamental e internacional con la construcción de una estructura para 19 carriles e igual número de casetas. El objetivo es que las firmas que trabajan en las calles adyacentes liberen esas vías. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:terminales_bimodalwgs84_18ae64dd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.145257, -16.538454, -68.087414, -16.491318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terminales_bimodalwgs84_18ae64dd`).
[^metadata]: Metadatos de geonode:terminales_bimodalwgs84_18ae64dd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_bimodalwgs84_18ae64dd/datapackage.json`).
