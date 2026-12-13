---
type: "Dataset"
title: "Puntos de Hospedaje en el Municipio de La Paz (2013)"
description: "Información geoespacial de localización de los puntos de hospedaje (hoteles, residenciales, alojamientos)en el área urbana de la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/metadata.json"
    title: "Metadatos de geonode:hospedajewgs84_fece1f75 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de Hospedaje en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:hospedajewgs84_fece1f75"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7423
      sha256: "8eb2f762e9c6af5eaee4893ef6a799bb366f01de9f747076641c327117810d2a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28949
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19043
      sha256: "148f11fede8542c4aa09e18d56affbb1b40d3c6d30ebda6b73f440437ac42a26"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153334, -16.571465, -68.081933, -16.482164]
---

# Puntos de Hospedaje en el Municipio de La Paz (2013)

Información geoespacial de localización de los puntos de hospedaje (hoteles, residenciales, alojamientos)en el área urbana de la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:hospedajewgs84_fece1f75`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-68.153334, -16.571465, -68.081933, -16.482164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospedajewgs84_fece1f75`).
[^metadata]: Metadatos de geonode:hospedajewgs84_fece1f75 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospedajewgs84_fece1f75/datapackage.json`).
