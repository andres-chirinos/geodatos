---
type: "Dataset"
title: "Manzanos de El Alto - 2013"
description: "Información geoespacial de la distribución de los manzanos en la ciudad de El Alto. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/metadata.json"
    title: "Metadatos de geonode:manzanos_el_altowgs84_99ba40bc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanos de El Alto - 2013"
    alt_label:
      - "geonode:manzanos_el_altowgs84_99ba40bc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5884214
      sha256: "b99a56a22e9320cfe3eda16ef16929ed23859412ee33c678bd545d3247bc8349"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17679363
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 916741
      sha256: "c48a9309d65bd7f3d653390b3cad3dc57feef7ba5b8971a777479666716225d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289834, -16.633923, -68.145323, -16.448941]
---

# Manzanos de El Alto - 2013

Información geoespacial de la distribución de los manzanos en la ciudad de El Alto. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:manzanos_el_altowgs84_99ba40bc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13334
- **Extensión WGS84:** `[-68.289834, -16.633923, -68.145323, -16.448941]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_el_altowgs84_99ba40bc`).
[^metadata]: Metadatos de geonode:manzanos_el_altowgs84_99ba40bc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_el_altowgs84_99ba40bc/datapackage.json`).
