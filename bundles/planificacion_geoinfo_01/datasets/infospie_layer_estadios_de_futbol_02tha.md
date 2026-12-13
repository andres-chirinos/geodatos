---
type: "Dataset"
title: "Estadios de Futbol"
description: "En el mapa se muestra la ubicación de los estadios de futbol describiendo su capacidad de publico y categoría de competición tanto futbol profesional y amateur, considerando los privados y del estado."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/metadata.json"
    title: "Metadatos de infospie:layer_estadios_de_futbol_02tha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estadios de Futbol"
    alt_label:
      - "infospie:layer_estadios_de_futbol_02tha"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7906
      sha256: "25e8d7ff6b965bbf79075fb4a5d1afd62e711fca7856be3a518f95a1f3657f78"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23770
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25684
      sha256: "1fc5d774d058f72d84632b0920afc350521159ab686ff06f5488a6563cef1aa5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.779188, -22.730613, -62.624322, -10.82214]
---

# Estadios de Futbol

En el mapa se muestra la ubicación de los estadios de futbol describiendo su capacidad de publico y categoría de competición tanto futbol profesional y amateur, considerando los privados y del estado.

## Ficha técnica

- **Capa original:** `infospie:layer_estadios_de_futbol_02tha`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-68.779188, -22.730613, -62.624322, -10.82214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estadios_de_futbol_02tha`).
[^metadata]: Metadatos de infospie:layer_estadios_de_futbol_02tha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estadios_de_futbol_02tha/datapackage.json`).
