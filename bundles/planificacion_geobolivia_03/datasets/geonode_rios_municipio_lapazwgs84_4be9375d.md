---
type: "Dataset"
title: "Ríos del Municipio de La Paz (2013)"
description: "El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/metadata.json"
    title: "Metadatos de geonode:rios_municipio_lapazwgs84_4be9375d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:rios_municipio_lapazwgs84_4be9375d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 187074
      sha256: "66e80e8cc6d254c887e0bd4abb928bb4f911d0d70e4f9165dfaf69c6e3788644"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 525837
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 89841
      sha256: "4119a8f2fb9b0d2c6b16567a5fc34fb60834788b1c98a9e3bb0fa5b08dcb0ca2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.356144, -16.742275, -67.312581, -15.247925]
---

# Ríos del Municipio de La Paz (2013)

El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:rios_municipio_lapazwgs84_4be9375d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 493
- **Extensión WGS84:** `[-68.356144, -16.742275, -67.312581, -15.247925]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_municipio_lapazwgs84_4be9375d`).
[^metadata]: Metadatos de geonode:rios_municipio_lapazwgs84_4be9375d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_municipio_lapazwgs84_4be9375d/datapackage.json`).
