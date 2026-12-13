---
type: "Dataset"
title: "Circuito Turístico del Municipio de La Paz"
description: "Información geoespacial del recorrido de los circuitos turísticos en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/metadata.json"
    title: "Metadatos de geonode:circuitos_turisticoswgs84_7a031232 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Circuito Turístico del Municipio de La Paz"
    alt_label:
      - "geonode:circuitos_turisticoswgs84_7a031232"
      - "geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4517
      sha256: "bba156a678837d47499370b6324f6599838b863e2461946dd47edeb2965c2ea6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3213
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17749
      sha256: "cc9eeb599300900474f8e476f4336e23e0223408a88081363288b939cd75372e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.09823, -16.579123, -68.074445, -16.550448]
---

# Circuito Turístico del Municipio de La Paz

Información geoespacial del recorrido de los circuitos turísticos en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuitos_turisticoswgs84_7a031232`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.09823, -16.579123, -68.074445, -16.550448]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticoswgs84_7a031232`).
[^metadata]: Metadatos de geonode:circuitos_turisticoswgs84_7a031232 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticoswgs84_7a031232/datapackage.json`).
