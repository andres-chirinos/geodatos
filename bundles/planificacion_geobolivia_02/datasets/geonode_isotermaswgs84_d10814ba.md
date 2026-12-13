---
type: "Dataset"
title: "Isotermas del Municipio de La Paz (2013)"
description: "Información geoespacial de la variación de temperaturas representadas por isotermas, el área urbana del municipio de La Paz presenta climas entre frios a templados. Por las características naturales y geográficas del municipio, se puede evidenciar que existen variaciones importantes de temperatura,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/metadata.json"
    title: "Metadatos de geonode:isotermaswgs84_d10814ba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isotermas del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:isotermaswgs84_d10814ba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38390
      sha256: "d77b07885cdfbf9f165ef939ef5f7b3647c8fc8af4fa94123f4d49ec8cb2a06c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92920
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37753
      sha256: "5501a4a03daf32426da668032c99d8534e26792c86c15020420b28916caa8ee9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.22897, -16.632618, -67.653123, -15.705925]
---

# Isotermas del Municipio de La Paz (2013)

Información geoespacial de la variación de temperaturas representadas por isotermas, el área urbana del municipio de La Paz presenta climas entre frios a templados. Por las características naturales y geográficas del municipio, se puede evidenciar que existen variaciones importantes de temperatura, es así que el Macrodistrito de Zongo, presenta temperaturas entre los 20ºC hasta los 30ºC y el Macrodistrito de Hampaturi, que presenta temperaturas que oscilan entre los 0ºC hasta los -5ºC. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:isotermaswgs84_d10814ba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.22897, -16.632618, -67.653123, -15.705925]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isotermaswgs84_d10814ba`).
[^metadata]: Metadatos de geonode:isotermaswgs84_d10814ba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermaswgs84_d10814ba/datapackage.json`).
