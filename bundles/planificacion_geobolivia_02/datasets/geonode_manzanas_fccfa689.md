---
type: "Dataset"
title: "Proyecto de catastro urbano de Mapiri - Bolivia (2012)"
description: "Información geoespacial del catastro urbano inmobiliario de Mapiri, registro en el cual se describen los bienes inmuebles urbanos (ubicación, dimensiones y uso) y sus propietarios, que se utiliza para establecer el monto de la contribución que se impone sobre los bienes inmuebles según su producció…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/metadata.json"
    title: "Metadatos de geonode:manzanas_fccfa689 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyecto de catastro urbano de Mapiri - Bolivia (2012)"
    alt_label:
      - "geonode:manzanas_fccfa689"
      - "geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31021
      sha256: "91efb619fff1c40441e60398c76625e7884b2240ca16720b2d44ad1577d2017d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 91177
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24905
      sha256: "d98c5ceb47c556430a6d6e1f9ef49b415d31f3039ad88d38793aea63a907e4fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.234352, -15.3177, -68.213615, -15.308483]
---

# Proyecto de catastro urbano de Mapiri - Bolivia (2012)

Información geoespacial del catastro urbano inmobiliario de Mapiri, registro en el cual se describen los bienes inmuebles urbanos (ubicación, dimensiones y uso) y sus propietarios, que se utiliza para establecer el monto de la contribución que se impone sobre los bienes inmuebles según su producción, su renta o su valor.En este caso se delimitaron únicamente los manzanos que componen el área urbana de Mapiri. Elaborado por el proyecto Catastro Urbano del Gobierno Autónomo Municipal de Mapiri (aprobado con Resolución Ministerial Nº 028 06/02/2009) a escala 1:1000.

## Ficha técnica

- **Capa original:** `geonode:manzanas_fccfa689`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-68.234352, -15.3177, -68.213615, -15.308483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_fccfa689`).
[^metadata]: Metadatos de geonode:manzanas_fccfa689 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_fccfa689/datapackage.json`).
