---
type: "Dataset"
title: "Cuencas del Municipio de La Paz (2013)"
description: "Información geoespacial de la distribución de las unidades o redes hidrográficas conocidas como cuencas, que abarcan el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/metadata.json"
    title: "Metadatos de geonode:cuencaswgs84_f8c59d3f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:cuencaswgs84_f8c59d3f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77202
      sha256: "6f43d7c74d0272308627c0a270c2cfbbd107a5ec0df63767bd3259d5fec856df"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267505
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57791
      sha256: "3efce17b4206c48b0907547054ca860f3af06922b4b3270b6576329918858e23"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.316789, -16.667532, -68.002717, -16.275869]
---

# Cuencas del Municipio de La Paz (2013)

Información geoespacial de la distribución de las unidades o redes hidrográficas conocidas como cuencas, que abarcan el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:cuencaswgs84_f8c59d3f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.316789, -16.667532, -68.002717, -16.275869]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencaswgs84_f8c59d3f`).
[^metadata]: Metadatos de geonode:cuencaswgs84_f8c59d3f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencaswgs84_f8c59d3f/datapackage.json`).
