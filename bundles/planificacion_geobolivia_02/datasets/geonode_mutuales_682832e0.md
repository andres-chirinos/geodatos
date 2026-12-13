---
type: "Dataset"
title: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia (2012)"
description: "Distribución espacial de los puntos de atención de las entidades financieras conocidas como \"Mutuales\" las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/metadata.json"
    title: "Metadatos de geonode:mutuales_682832e0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia (2012)"
    alt_label:
      - "geonode:mutuales_682832e0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8887
      sha256: "64f376bc48f310bc9376f2de3c14f59daad9e33a08f8052d0f182a8e3bf5ad52"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44267
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21245
      sha256: "010fda32cbdb355ff69b7f48ffc534e54144d2948cb59f31e4bfd366a4132937"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.754239, -22.089606, -63.134817, -10.810592]
---

# Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia (2012)

Distribución espacial de los puntos de atención de las entidades financieras conocidas como "Mutuales" las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:mutuales_682832e0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114
- **Extensión WGS84:** `[-68.754239, -22.089606, -63.134817, -10.810592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mutuales_682832e0`).
[^metadata]: Metadatos de geonode:mutuales_682832e0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mutuales_682832e0/datapackage.json`).
